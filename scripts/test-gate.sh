#!/usr/bin/env bash
# Regression tests for the publish gate. Each case is a known way to leak; each must be blocked.
# Runs in throwaway repos with a fake denylist, so it is safe in CI.
set -uo pipefail
SRC="$(git rev-parse --show-toplevel)"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
export GATE_TEST=1 TGL_DENYLIST="$T/deny.txt"
printf '# test list\nacmeclientx\nklientżółw\n' > "$TGL_DENYLIST"
NR="1+bot@users.noreply.github.com"
pass=0; failn=0
# Leak fixtures are assembled at runtime so this file itself passes the public scan.
AT="@"; MAIL="a${AT}gmail.com"; PMAIL="me${AT}private.io"
DOCID="1AbCdEfGhIjKlMn""OpQrStUvWxYz0123456789"; CHAN="C012AB""3CDEF"

fresh() {
  rm -rf "$T/r" "$T/remote.git"
  mkdir "$T/r" && cd "$T/r" || exit 2
  git init -q -b main && git config user.name "Test" && git config user.email "$NR"
  git config core.hooksPath scripts/hooks && git config core.quotepath true
  mkdir -p scripts/hooks && for f in check.sh public-scan.py export-workflow.py check-links.py; do cp "$SRC/scripts/$f" scripts/; done && cp "$SRC"/scripts/hooks/pre-push scripts/hooks/
  cp "$SRC"/.gitleaks.toml . && printf 'ok\n' > README.md
  git add -A && git commit -qm "init"
  git init -q --bare "$T/remote.git" && git remote add t "$T/remote.git"
}
blocked() {  # $1 = case name; rest = command that must fail
  local name="$1"; shift
  if "$@" >/dev/null 2>&1; then echo "FAIL  $name (not blocked)"; failn=$((failn+1)); else echo "ok    $name"; pass=$((pass+1)); fi
}
allowed() {
  local name="$1"; shift
  if "$@" >/dev/null 2>&1; then echo "ok    $name"; pass=$((pass+1)); else echo "FAIL  $name (blocked a clean push)"; failn=$((failn+1)); fi
}
push() { git push -q t "$@"; }

fresh; allowed "clean push passes" push main
fresh; blocked "missing denylist" env TGL_DENYLIST=/nonexistent scripts/check.sh
fresh; : > "$T/empty"; blocked "empty denylist" env TGL_DENYLIST="$T/empty" scripts/check.sh
fresh; echo "mail $MAIL" > f.md; git add f.md; git commit -qm f; blocked "e-mail in file" push main
fresh; echo "AcmeClientX" > f.md; git add f.md; git commit -qm f; blocked "denylisted name in file" push main
fresh; git -c user.email="$PMAIL" commit -q --allow-empty -m x; blocked "personal author e-mail" push main
fresh; git -c user.name="Bob AcmeClientX" commit -q --allow-empty -m x; blocked "denylisted author name" push main
fresh; git tag -a v1 -m "for acmeclientx"; blocked "annotated tag message" push v1
fresh; git -c user.email="$PMAIL" tag -a v1 -m "release"; blocked "tagger e-mail" push v1
fresh; allowed "clean branch, clean dest" push main:refs/heads/feature
fresh; blocked "destination ref name" push main:refs/heads/acmeclientx-work
fresh; echo "acmeclientx" > f.md; git add f.md; git commit -qm f; sha=$(git rev-parse HEAD); git reset -q --hard HEAD~1
blocked "outgoing sha not on any ref" push "$sha:refs/heads/x"
fresh; git switch -q -c b; echo b > b.md; git add b.md; git commit -qm b; git switch -q main; echo m > m.md; git add m.md; git commit -qm m
git merge -q --no-commit b >/dev/null 2>&1; echo "acmeclientx" > merged.md; git add merged.md; git commit -qm merge
git rm -q merged.md; git commit -qm cleanup; blocked "merge-only content removed later" push main
fresh; echo x > "klientżółw.txt"; git add -A; git commit -qm f; blocked "accented denylisted file name" push main
fresh; echo "# acmeclientx" >> scripts/public-scan.py; git add -A; git commit -qm f; blocked "denylist inside the scanner" push main
fresh; cat > in.json <<J
{"name":"w","nodes":[{"name":"Read","type":"n8n-nodes-base.httpRequest","typeVersion":4,"position":[0,0],
"parameters":{"url":"https://docs.google.com/spreadsheets/d/${DOCID}/edit","jsonBody":"={}"}}],"connections":{}}
J
python3 scripts/export-workflow.py in.json out.json >/dev/null 2>&1
blocked "sheet ID survives in export" grep -q "1AbCdEfGh" out.json
echo "{\"url\":\"https://<HOST>/spreadsheets/d/${DOCID}/edit\"}" > h.json
blocked "doc ID without Google host" python3 scripts/public-scan.py h.json

fresh; cat > in2.json <<J
{"name":"w","nodes":[{"name":"Slack","type":"n8n-nodes-base.httpRequest","typeVersion":4,"position":[0,0],
"parameters":{"url":"https://slack.com/api/conversations.history?channel=${CHAN}"}},
{"name":"Notion","type":"n8n-nodes-base.httpRequest","typeVersion":4,"position":[0,0],
"parameters":{"url":"https://api.notion.com/v1/pages/${CHAN}x"}}],"connections":{}}
J
python3 scripts/export-workflow.py in2.json out2.json >/dev/null 2>&1
blocked "short resource ID survives on a public API URL" grep -q "${CHAN}" out2.json
allowed "public API shape kept" grep -q "api.notion.com/v1/pages/<ID>" out2.json
fresh; cp README.md acmeclientx.md; git add -A; git commit -qm add; git rm -q acmeclientx.md; git commit -qm rm
blocked "private file name on a reused blob, removed later" push main
fresh; git tag -a inner -m "note acmeclientx"; git tag -a outer inner -m "release" 2>/dev/null; git tag -d inner >/dev/null
blocked "nested annotated tag" push outer
fresh; echo "contact $MAIL" > public-scan.py; git add public-scan.py; git commit -qm f
blocked "scanner exemption only at its own path" push main

fresh; cat > in3.json <<J
{"name":"w","nodes":[{"name":"Expr","type":"n8n-nodes-base.httpRequest","typeVersion":4,"position":[0,0],
"parameters":{"url":"={{ 'https://slack.com/api/conversations.history?channel=${CHAN}&latest=' + \$json.ts }}"}},
{"name":"Seg","type":"n8n-nodes-base.httpRequest","typeVersion":4,"position":[0,0],
"parameters":{"url":"=https://api.notion.com/v1/pages/{{ '${CHAN}' }}"}}],"connections":{}}
J
python3 scripts/export-workflow.py in3.json out3.json >/dev/null 2>&1
blocked "resource ID inside a URL expression" grep -q "${CHAN}" out3.json
cat > in4.json <<J
{"name":"w","nodes":[{"name":"Dyn","type":"n8n-nodes-base.httpRequest","typeVersion":4,"position":[0,0],
"parameters":{"url":"={{ \$json.baseUrl + '/api/conversations.history?channel=${CHAN}' }}"}},
{"name":"Ref","type":"n8n-nodes-base.httpRequest","typeVersion":4,"position":[0,0],
"parameters":{"url":"={{ \$json.url }}"}}],"connections":{}}
J
python3 scripts/export-workflow.py in4.json out4.json >/dev/null 2>&1
blocked "resource ID in a dynamic-base URL expression" grep -q "${CHAN}" out4.json
allowed "pure reference expression kept" grep -q '"={{ \$json.url }}"' out4.json
fresh; HP="Us""ers"; mkdir -p "archive/$HP/someone"; echo note > "archive/$HP/someone/n.md"; git add -A; git commit -qm a; git rm -rq archive; git commit -qm rm
blocked "home path in an old tree" push main

fresh; git commit -q --allow-empty -m "Revert: this reverts commit $(git rev-parse HEAD)"
allowed "commit SHA in a message" push main
fresh; git -c user.email="$PMAIL" commit -q --allow-empty -m "Merge abc into def" 2>/dev/null
blocked "merge commit with an account e-mail" push main

echo "gate tests: $pass passed, $failn failed"
[[ $failn == 0 ]]
