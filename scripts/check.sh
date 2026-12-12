#!/usr/bin/env bash
# Every check in one command. The pre-push hook and CI both run this.
# Local runs are fail-closed: missing gitleaks or a missing/empty private denylist = failure.
# CI runs (--ci, only on GitHub Actions) use public rules only; the denylist never leaves the laptop.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

CI_MODE=0
if [[ "${1:-}" == "--ci" ]]; then
  [[ "${GITHUB_ACTIONS:-}" == "true" ]] || { echo "check: --ci is only for GitHub Actions" >&2; exit 2; }
  CI_MODE=1
fi
DENYLIST="${TGL_DENYLIST:-$HOME/.config/tgl/denylist.txt}"
fail=0
step() { printf '\n== %s\n' "$1"; }

step "gitleaks (full history)"
command -v gitleaks >/dev/null || { echo "check: gitleaks is not installed (brew install gitleaks)" >&2; exit 2; }
gitleaks git --redact --no-banner --config .gitleaks.toml . || fail=1

step "gitleaks (working tree)"
gitleaks dir --redact --no-banner --config .gitleaks.toml . || fail=1

step "public-safety scan"
if [[ $CI_MODE == 1 ]]; then
  python3 scripts/public-scan.py --history || fail=1
else
  [[ -s "$DENYLIST" ]] || { echo "check: private denylist missing or empty at $DENYLIST - push blocked" >&2; exit 2; }
  # PUBLIC_SCAN_ARGS comes from the pre-push hook: --ref/--rev for this push. Git ref names and SHAs hold no spaces.
  # shellcheck disable=SC2086
  python3 scripts/public-scan.py --history --denylist "$DENYLIST" ${PUBLIC_SCAN_ARGS:-} || fail=1
  untracked=()
  while IFS= read -r -d '' f; do untracked+=("$f"); done < <(git ls-files -z --others --exclude-standard)
  if (( ${#untracked[@]} )); then
    echo "untracked files (not pushed, scanned anyway):"
    python3 scripts/public-scan.py --denylist "$DENYLIST" "${untracked[@]}" || fail=1
  fi
fi

step "JSON valid"
while IFS= read -r f; do
  python3 -m json.tool "$f" >/dev/null 2>&1 || { echo "invalid JSON: $f"; fail=1; }
done < <(git ls-files '*.json')

if [[ -z "${GATE_TEST:-}" ]]; then
  step "gate regression tests"
  bash scripts/test-gate.sh || fail=1
fi

step "markdown links"
python3 scripts/check-links.py || fail=1

if [[ $fail == 0 ]]; then echo; echo "check: all green"; else echo; echo "check: FAILED" >&2; fi
exit $fail
