#!/usr/bin/env python3
"""Turn a private n8n workflow export into a public one. The only way n8n JSON enters this repo.

Usage: export-workflow.py <private-export.json> <public-output.json>

Keeps only an allowlist of fields. Drops pinned data, owner and sharing info, IDs, version copies.
Replaces credentials and resource IDs with <PLACEHOLDERS>. Lists the nodes a human must read
(code, prompts, HTTP bodies), then runs the public scan on the output.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

NODE_KEYS = ["name", "type", "typeVersion", "position", "parameters", "disabled", "notes"]
SETTINGS_KEYS = ["executionOrder"]
ID_PARAM = re.compile(r"(?:^|_)(?:id|ids)$|Id$|^(?:documentId|databaseId|sheetId|spreadsheetId|calendarId|channelId|chatId|folderId|baseId|tableId|pageId|blockId|workflowId)$", re.I)
URL_PARAM = re.compile(r"^(?:url|endpoint|baseUrl|webhookUrl)$", re.I)
# Public API hosts whose URLs may stay as they are, if the path holds no ID-like segment.
PUBLIC_HOSTS = {"api.notion.com", "api.openai.com", "api.anthropic.com", "openrouter.ai",
                "generativelanguage.googleapis.com", "api.elevenlabs.io", "slack.com"}
READ_BY_HAND = re.compile(r"jsCode|pythonCode|functionCode|prompt|systemMessage|text|messages|jsonBody|body|html|subject|query|url|endpoint|baseUrl|webhookUrl", re.I)


def placeholder(label):
    return f"<{re.sub(r'[^A-Z0-9]+', '_', label.upper()).strip('_')}>"


def clean_url(v):
    """Keep only the shape of a known public API URL. Path segments that are not plain lowercase
    words (or a version like v1) become <ID>; the query string becomes <QUERY>. Any other host: <URL>.
    {{ expressions }} are kept; URL fields are also listed for reading by hand."""
    m = re.match(r"^(=?)(https?://)([^/?#{}'\"]+)([^?#]*)(\?[^#]*)?$", v)
    if not m:
        # Anything else is kept only if it is a pure reference with no literal text, like
        # "={{ $json.url }}". Expressions with literals ("={{ $json.base + '/x?id=C0..' }}") and
        # plain non-URL strings cannot be cleaned piece by piece: the whole value goes.
        if re.fullmatch(r"=\{\{\s*\$[A-Za-z0-9_.$\[\]()]*\s*\}\}", v.strip()):
            return v
        return "=<URL>" if v.startswith("=") else ("<URL>" if v else v)
    eq, scheme, host, path, query = m.group(1), m.group(2), m.group(3).lower(), m.group(4), m.group(5)
    if host not in PUBLIC_HOSTS:
        return eq + "<URL>"
    segs = []
    for seg in path.split("/"):
        # {{ }} segments are kept only when they hold no string literal (no quotes).
        if seg == "" or re.fullmatch(r"[a-z][a-z._-]*|v\d+|\{\{[^'\"`]*\}\}", seg):
            segs.append(seg)
        else:
            segs.append("<ID>")
    return eq + scheme + host + "/".join(segs) + ("?<QUERY>" if query else "")


def clean_rl(value, key):
    """n8n resource locator: keep the mode, replace the value, drop cached names and URLs."""
    return {"__rl": True, "mode": value.get("mode", "id"), "value": placeholder(f"{key}_id")}


def clean_params(obj, node_type, key=""):
    if isinstance(obj, dict):
        if obj.get("__rl"):
            return clean_rl(obj, key or "resource")
        out = {}
        for k, v in obj.items():
            if k in ("cachedResultName", "cachedResultUrl"):
                continue
            if isinstance(v, str) and v and not v.startswith("={{") and ID_PARAM.search(k):
                out[k] = placeholder(f"{k}")
            elif isinstance(v, str) and URL_PARAM.match(k):
                out[k] = clean_url(v)
            elif k == "path" and "webhook" in node_type.lower():
                out[k] = "<WEBHOOK_PATH>"
            else:
                out[k] = clean_params(v, node_type, k)
        return out
    if isinstance(obj, list):
        return [clean_params(v, node_type, key) for v in obj]
    return obj


def clean_node(node, review):
    out = {k: node[k] for k in NODE_KEYS if k in node}
    out["parameters"] = clean_params(node.get("parameters", {}), node.get("type", ""))
    if node.get("credentials"):
        out["credentials"] = {
            ctype: {"id": "<CREDENTIAL_ID>", "name": f"<{ctype} credential>"} for ctype in node["credentials"]
        }
    hits = sorted({k for k in json.dumps(node.get("parameters", {})).split('"') if READ_BY_HAND.fullmatch(k)})
    if hits:
        review.append(f"  - {node.get('name')}: {', '.join(hits)}")
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    wf = json.loads(src.read_text(encoding="utf-8"))
    review = []
    out = {
        "name": wf.get("name", "workflow"),
        "nodes": [clean_node(n, review) for n in wf.get("nodes", [])],
        "connections": wf.get("connections", {}),
        "settings": {k: wf["settings"][k] for k in SETTINGS_KEYS if k in wf.get("settings", {})},
    }
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {dst} ({len(out['nodes'])} nodes)")
    print("Dropped: pinData, meta, shared/owner, activeVersion, ids, versionId, tags, staticData.")
    if review:
        print("Read these by hand before commit (prompts, code, bodies can hold names or data):")
        print("\n".join(review))
    scan = Path(__file__).with_name("public-scan.py")
    return subprocess.run([sys.executable, str(scan), str(dst)]).returncode


if __name__ == "__main__":
    sys.exit(main())
