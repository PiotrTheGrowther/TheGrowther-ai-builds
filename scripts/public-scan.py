#!/usr/bin/env python3
"""Public-safety scan. Fails on anything that must not be published.

Usage:
  public-scan.py [--history] [--denylist PATH] [--rev SHA ...] [--ref NAME ...] [FILE ...]

  FILE ...     files to scan (default: every tracked file)
  --history    also scan everything Git would publish: every blob in every commit tree on every ref
               (merges and later-deleted content included), every path, commit and tag metadata
               (names, e-mails, messages) and ref names
  --rev SHA    extra objects to include in the history scan (the pre-push hook passes outgoing SHAs)
  --ref NAME   extra ref names to check (the pre-push hook passes destination refs)
  --denylist   private list of names, one per line, case-insensitive (never stored in this repo)

Output is "where: rule". Matched values are never printed, so CI logs stay safe.
Exit code: 0 clean, 1 findings, 2 setup error.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

SELF = "scripts/public-scan.py"

RULES = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")),
    ("ipv4", re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")),
    ("webhook-url", re.compile(r"/webhook(?:-test)?/|hooks\.slack\.com|discord(?:app)?\.com/api/webhooks|api\.telegram\.org/bot", re.I)),
    ("google-doc-id", re.compile(r"/(?:spreadsheets|document|presentation|forms|file)/d/[A-Za-z0-9_-]{10,}|/folders/[A-Za-z0-9_-]{15,}", re.I)),
    ("uuid", re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b")),
    ("hex32-id", re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")),
    ("n8n-id", re.compile(r'"(?:id|workflowId|versionId|webhookId)"\s*:\s*"(?!<)[A-Za-z0-9_-]{10,}"')),
    ("n8n-host", re.compile(r"\.n8n\.cloud\b|app\.n8n\.io/workflow", re.I)),
    ("home-path", re.compile(r"/Users/[^/\s]+/|/home/[^/\s]+/|C:\\Users\\", re.I)),
    ("secret-assignment", re.compile(r"(?:api[_-]?key|token|secret|password|bearer)\s*[:=]\s*[\"'](?!<)[^\"'\s]{8,}", re.I)),
    ("long-id", re.compile(r"(?<![A-Za-z0-9_-])(?=[A-Za-z0-9_-]*\d)(?=[A-Za-z0-9_-]*[A-Za-z])[A-Za-z0-9_-]{40,}(?![A-Za-z0-9_-])")),
]

ALLOW = {
    "email": re.compile(r"@users\.noreply\.github\.com|noreply@anthropic\.com|@example\.(?:com|org)|git@github\.com", re.I),
    "ipv4": re.compile(r"\b(?:127\.0\.0\.1|0\.0\.0\.0)\b"),
    # Git commit SHAs (revert messages, PR links) and SHA-256 digests (pinned checksums).
    # Secrets in hex are gitleaks' job.
    "long-id": re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$"),
}

NOREPLY = re.compile(r"@users\.noreply\.github\.com$|^noreply@anthropic\.com$|^noreply@github\.com$")
ZERO = re.compile(r"^0+$")


def git(*args, inp=None, binary=False):
    r = subprocess.run(["git", *args], input=inp, capture_output=True, text=not binary, check=True)
    return r.stdout


def load_denylist(path):
    p = Path(path).expanduser()
    if not p.is_file():
        sys.exit(f"setup error: denylist not found at {p}")
    entries = [ln.strip().casefold() for ln in p.read_text(encoding="utf-8").splitlines()]
    entries = [e for e in entries if e and not e.startswith("#")]
    if not entries:
        sys.exit(f"setup error: denylist at {p} is empty")
    return entries


def check_text(text, deny, rules=True):
    """Rule names and denylist entry numbers that match. Never the matched value."""
    hits = []
    if rules:
        for name, rx in RULES:
            for m in rx.finditer(text):
                allow = ALLOW.get(name)
                if allow and allow.search(m.group(0)):
                    continue
                hits.append(name)
                break
    low = text.casefold()
    hits += [f"denylist entry #{i}" for i, e in enumerate(deny, 1) if e in low]
    return hits


def scan_lines(where, data, deny, out, rules=True):
    if b"\0" in data[:8192]:
        print(f"note: {where} is binary - open it and check it by hand", file=sys.stderr)
        return
    for n, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
        for rule in check_text(line, deny, rules):
            out.append(f"{where}:{n}: {rule}")


def scan_files(files, deny, out):
    for f in files:
        for rule in check_text(f, deny):
            out.append(f"{f}: file name: {rule}")
        p = Path(f)
        if p.is_file():
            # The scanner's own source holds rule literals: public rules skip it, the denylist never does.
            scan_lines(f, p.read_bytes(), deny, out, rules=(f != SELF))


def check_identity(where, name, email, deny, out):
    for rule in check_text(name, deny):
        out.append(f"{where} name: {rule}")
    if not NOREPLY.search(email.strip().strip("<>")):
        out.append(f"{where} e-mail is not a noreply address")


def scan_history(deny, out, revs, refs):
    roots = ["--all", *revs]
    # Ref names: every local ref plus the destination refs of this push.
    for ref in git("for-each-ref", "--format=%(refname)").splitlines() + refs:
        for rule in check_text(ref, deny):
            out.append(f"ref {ref}: {rule}")
    # Commit metadata: author and committer names and e-mails, messages.
    log = git("log", *roots, "--format=%H%x00%an%x00%ae%x00%cn%x00%ce%x00%B%x1e")
    for rec in log.split("\x1e"):
        rec = rec.strip("\n")
        if not rec:
            continue
        h, an, ae, cn, ce, body = rec.split("\x00", 5)
        c = f"commit {h[:7]}"
        check_identity(f"{c} author", an, ae, deny, out)
        check_identity(f"{c} committer", cn, ce, deny, out)
        for line in body.splitlines():
            for rule in check_text(line, deny):
                out.append(f"{c} message: {rule}")
    # Every reachable object: rev-list lists commits, trees, blobs and the tag objects refs point at.
    objs = git("rev-list", "--objects", "--no-object-names", *roots).split()
    kinds = {}
    if objs:
        for ln in git("cat-file", "--batch-check=%(objectname) %(objecttype)", inp="\n".join(objs) + "\n").splitlines():
            sha, _, kind = ln.partition(" ")
            kinds[sha] = kind
    # Annotated tags: every tag object on a ref, in the outgoing set or reachable, and every tag
    # those tags point at (nested tags survive even after their own ref is deleted).
    pending = [s for s, k in kinds.items() if k == "tag"]
    pending += [ln.split()[1] for ln in git("for-each-ref", "--format=%(objecttype) %(objectname)").splitlines() if ln.startswith("tag ")]
    pending += [r for r in revs if git("cat-file", "-t", r).strip() == "tag"]
    seen_tags = set()
    tree_targets = [r for r in revs if git("cat-file", "-t", r).strip() == "tree"]
    while pending:
        t = pending.pop()
        if t in seen_tags:
            continue
        seen_tags.add(t)
        raw = git("cat-file", "tag", t)
        head, _, msg = raw.partition("\n\n")
        target, ttype = None, None
        for line in head.splitlines():
            if line.startswith("object "):
                target = line.split()[1]
            elif line.startswith("type "):
                ttype = line.split()[1]
            elif line.startswith("tagger "):
                m = re.match(r"tagger (.*) <([^>]*)>", line)
                if m:
                    check_identity(f"tag {t[:7]} tagger", m.group(1), m.group(2), deny, out)
            elif line.startswith("tag "):
                for rule in check_text(line[4:], deny):
                    out.append(f"tag {t[:7]} name: {rule}")
        for line in msg.splitlines():
            for rule in check_text(line, deny):
                out.append(f"tag {t[:7]} message: {rule}")
        if ttype == "tag" and target:
            pending.append(target)
        elif ttype == "tree" and target:
            tree_targets.append(target)
    # Every full path in every reachable commit tree (and trees that tags point at), each checked
    # once with its whole path: one blob can sit under many names, path rules need the directories,
    # and a private path stays published in an old tree even after the file is gone.
    commits = [s for s, k in kinds.items() if k == "commit"]
    roots_tree = commits + tree_targets
    self_blobs = set()
    blob_path = {}
    seen_paths = set()
    for root in roots_tree:
        r = subprocess.run(["git", "rev-parse", "-q", "--verify", f"{root}:{SELF}"], capture_output=True, text=True)
        if r.returncode == 0:
            self_blobs.add(r.stdout.strip())
        for entry in git("ls-tree", "-r", "-t", "-z", "--full-tree", root).split("\0"):
            if not entry:
                continue
            meta, _, path = entry.partition("\t")
            _, etype, esha = meta.split()
            if etype == "blob":
                blob_path.setdefault(esha, set()).add(path)
            if path in seen_paths:
                continue
            seen_paths.add(path)
            for rule in check_text(path, deny):
                out.append(f"history path {path!r}: {rule}")
    # Blob contents, each unique blob once. Covers merges and content deleted later.
    blobs = [s for s, k in kinds.items() if k == "blob"]
    if not blobs:
        return
    raw = git("cat-file", "--batch", inp=("\n".join(blobs) + "\n").encode(), binary=True)
    pos = 0
    while pos < len(raw):
        nl = raw.index(b"\n", pos)
        sha, _, size = raw[pos:nl].decode().split()
        start = nl + 1
        data = raw[start:start + int(size)]
        pos = start + int(size) + 1
        names = blob_path.get(sha, {"?"})
        # Public rules skip only the scanner's own source at its own path; the denylist never skips.
        scan_lines(f"history blob {sha[:7]} ({', '.join(sorted(names))})", data, deny, out, rules=sha not in self_blobs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--history", action="store_true")
    ap.add_argument("--denylist")
    ap.add_argument("--rev", action="append", default=[])
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    deny = load_denylist(a.denylist) if a.denylist else []
    revs = [r for r in a.rev if r and not ZERO.match(r)]
    files = a.files or [f for f in git("ls-files", "-z").split("\0") if f]
    out = []
    scan_files(files, deny, out)
    if a.history or revs or a.ref:
        scan_history(deny, out, revs, a.ref)
    found = list(dict.fromkeys(out))
    for line in found:
        print(line)
    if found:
        print(f"public-scan: {len(found)} finding(s). Values are not printed; open the place shown.", file=sys.stderr)
        return 1
    print(f"public-scan: clean ({len(files)} files{', history' if a.history else ''}{', denylist' if deny else ''})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
