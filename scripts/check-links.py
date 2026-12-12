#!/usr/bin/env python3
"""Relative links in tracked markdown files must point at files that exist."""
import re
import subprocess
import sys
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
bad = 0
for f in subprocess.run(["git", "ls-files", "*.md"], capture_output=True, text=True, check=True).stdout.splitlines():
    in_code = False
    for n, line in enumerate(Path(f).read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        for target in LINK.findall(line):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0].split(":", 1)[0]
            if path and not (Path(f).parent / path).exists():
                print(f"{f}:{n}: broken link -> {target}")
                bad += 1
print(f"links: {'clean' if not bad else f'{bad} broken'}")
sys.exit(1 if bad else 0)
