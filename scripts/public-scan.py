#!/usr/bin/env python3
"""Public-safety scan. Fails on anything that must not be published.

Usage:
  public-scan.py [--history] [--denylist PATH] [FILE ...]

  FILE ...     files to scan (default: every tracked file)
  --history    also scan every commit on every ref: added lines, messages, author and committer e-mails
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
    ("google-doc-id", re.compile(r"docs\.google\.com/(?:spreadsheets|document|presentation|forms)/d/|drive\.google\.com/(?:file/d|drive/folders)/", re.I)),
    ("uuid", re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b")),
    ("hex32-id", re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")),
    ("n8n-id", re.compile(r'"(?:id|workflowId|versionId|webhookId)"\s*:\s*"(?!<)[A-Za-z0-9_-]{10,}"')),
    ("n8n-host", re.compile(r"\.n8n\.cloud\b|app\.n8n\.io/workflow", re.I)),
    ("home-path", re.compile(r"/Users/[^/\s]+/|/home/[^/\s]+/|C:\\Users\\", re.I)),
    ("secret-assignment", re.compile(r"(?:api[_-]?key|token|secret|password|bearer)\s*[:=]\s*[\"'](?!<)[^\"'\s]{8,}", re.I)),
]

ALLOW = {
    "email": re.compile(r"@users\.noreply\.github\.com|noreply@anthropic\.com|@example\.(?:com|org)|git@github\.com", re.I),
    "ipv4": re.compile(r"\b(?:127\.0\.0\.1|0\.0\.0\.0)\b"),
}

AUTHOR_OK = re.compile(r"@users\.noreply\.github\.com$|^noreply@anthropic\.com$|^noreply@github\.com$")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def load_denylist(path):
    p = Path(path).expanduser()
    if not p.is_file():
        sys.exit(f"setup error: denylist not found at {p}")
    entries = [ln.strip().casefold() for ln in p.read_text(encoding="utf-8").splitlines()]
    entries = [e for e in entries if e and not e.startswith("#")]
    if not entries:
        sys.exit(f"setup error: denylist at {p} is empty")
    return entries


def check_line(text, deny):
    hits = []
    for name, rx in RULES:
        for m in rx.finditer(text):
            allow = ALLOW.get(name)
            if allow and allow.search(m.group(0)):
                continue
            hits.append(name)
            break
    low = text.casefold()
    for i, entry in enumerate(deny, 1):
        if entry in low:
            hits.append(f"denylist entry #{i}")
    return hits


def scan_files(files, deny, out):
    for f in files:
        if f == SELF:
            continue
        p = Path(f)
        if not p.is_file():
            continue
        data = p.read_bytes()
        if b"\0" in data[:8192]:
            print(f"note: {f} is binary - open it and check it by hand", file=sys.stderr)
            continue
        for n, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
            for rule in check_line(line, deny):
                out.append(f"{f}:{n}: {rule}")
        for rule in check_line(f, deny):
            out.append(f"{f}: file name: {rule}")


def scan_history(deny, out):
    try:
        log = git("log", "--all", "-p", "--no-color", "--no-ext-diff",
                  "--format=@@COMMIT %h%n@@AUTHOR %ae%n@@COMMITTER %ce%n@@MSG%n%B%n@@END")
    except subprocess.CalledProcessError:
        return
    for ref in git("for-each-ref", "--format=%(refname:short)").splitlines():
        for rule in check_line(ref, deny):
            out.append(f"ref {ref}: {rule}")
    commit, path, in_msg = "?", "", False
    for line in log.splitlines():
        if line.startswith("@@COMMIT "):
            commit, path, in_msg = line.split()[1], "", False
            continue
        if line.startswith("@@AUTHOR ") or line.startswith("@@COMMITTER "):
            who, addr = line.split(" ", 1)
            if not AUTHOR_OK.search(addr.strip()):
                out.append(f"commit {commit}: {who[2:].lower()} e-mail is not a noreply address")
            continue
        if line == "@@MSG":
            in_msg = True
            continue
        if line == "@@END":
            in_msg = False
            continue
        if in_msg:
            for rule in check_line(line, deny):
                out.append(f"commit {commit} message: {rule}")
            continue
        if line.startswith("diff --git "):
            path = line.split(" b/", 1)[-1]
            for rule in check_line(path, deny):
                out.append(f"commit {commit} path {path}: {rule}")
            continue
        if line.startswith("+") and not line.startswith("+++") and path != SELF:
            for rule in check_line(line[1:], deny):
                out.append(f"commit {commit} {path}: {rule}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--history", action="store_true")
    ap.add_argument("--denylist")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    deny = load_denylist(a.denylist) if a.denylist else []
    files = a.files or git("ls-files").splitlines()
    out = []
    scan_files(files, deny, out)
    if a.history:
        scan_history(deny, out)
    for line in dict.fromkeys(out):
        print(line)
    if out:
        print(f"public-scan: {len(set(out))} finding(s). Values are not printed; open the place shown.", file=sys.stderr)
        return 1
    print(f"public-scan: clean ({len(files)} files{', history' if a.history else ''}{', denylist' if deny else ''})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
