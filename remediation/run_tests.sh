#!/usr/bin/env bash
# Fail-closed regression tests.
#
# Usage:
#   CAIN_IR=/path/to/cain-42-independent-review ./remediation/run_tests.sh
#
# The suite never modifies the sealed bundles: every mutation is made on a
# temporary copy.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
IR="${CAIN_IR:-/root/cain-studio-platform/cain-42-independent-review}"
BUNDLE="$IR/evidence/ksr92-attested"
DENIED="$IR/evidence/ksr83-attested"
TRUST="$HERE/trust_root.example.json"
PY="${PYTHON:-python3}"
TMP="$(mktemp -d /tmp/opencode/cain-failclosed-XXXXXX)"
trap 'rm -rf "$TMP"' EXIT

pass=0; fail=0
expect() { # name expected actual
  if [ "$2" = "$3" ]; then echo "PASS $1 ($3)"; pass=$((pass+1));
  else echo "FAIL $1 (expected $2, got $3)"; fail=$((fail+1)); fi
}
run() { # bundle trust mode
  set +e
  "$PY" -I "$HERE/fail_closed_verify.py" "$1" --trust-root "$2" --mode "$3" >"$TMP/out.json" 2>"$TMP/err"
  echo $?
  set -e
}

echo "== 1. clean attested KSR-92, artifact mode =="
expect "clean_artifact" 0 "$(run "$BUNDLE" "$TRUST" artifact)"

echo "== 2. clean attested KSR-92, scientific mode (no independent signer/TSA) =="
expect "clean_scientific_refused" 1 "$(run "$BUNDLE" "$TRUST" scientific)"

echo "== 3. same bundle, trust root inside the bundle =="
cp -r "$BUNDLE" "$TMP/bundle-inside"
cp "$TRUST" "$TMP/bundle-inside/trust_root.json"
expect "trust_root_inside_refused" 1 "$(run "$TMP/bundle-inside" "$TMP/bundle-inside/trust_root.json" artifact)"

echo "== 4. delete SIGNATURES.json =="
cp -r "$BUNDLE" "$TMP/nosig"
rm "$TMP/nosig/SIGNATURES.json"
expect "missing_signature_refused" 1 "$(run "$TMP/nosig" "$TRUST" artifact)"

echo "== 5. mutate one payload byte, leave manifest stale =="
cp -r "$BUNDLE" "$TMP/byte"
printf ' ' >> "$TMP/byte/KSR92_STATISTICS.json"
expect "stale_manifest_refused" 1 "$(run "$TMP/byte" "$TRUST" artifact)"

echo "== 6. fully self-consistent forgery, signature stale =="
cp -r "$BUNDLE" "$TMP/forged"
"$PY" - "$TMP/forged" <<'PY'
import hashlib, json, pathlib, sys
b = pathlib.Path(sys.argv[1])
raw = json.loads((b / "KSR92_RAW_RESULTS.json").read_text())
raw["lineages"][0]["heldout_cost"] = 0.0001
(b / "KSR92_RAW_RESULTS.json").write_text(json.dumps(raw, indent=1))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
names = sorted(p.name for p in b.iterdir() if p.is_file() and p.name not in {"MANIFEST.sha256", "MERKLE_ROOT.txt", "INDEX.json", "SIGNATURES.json", "KSR92_OMEGA_SEAL.json"})
lines = [(sha(b / n), n) for n in names]
(b / "MANIFEST.sha256").write_text("\n".join(f"{h}  {n}" for h, n in lines) + "\n")
level = [h for h, _ in lines]
while len(level) > 1:
    if len(level) % 2: level.append(level[-1])
    level = [hashlib.sha256((level[i] + level[i + 1]).encode()).hexdigest() for i in range(0, len(level), 2)]
(b / "MERKLE_ROOT.txt").write_text(level[0] + "\n")
idx = json.loads((b / "INDEX.json").read_text())
idx["files"] = [n for _, n in lines]
idx["record_hashes"] = dict(lines)
idx["merkle_root"] = level[0]
(b / "INDEX.json").write_text(json.dumps(idx, indent=1) + "\n")
PY
expect "self_consistent_forgery_refused" 1 "$(run "$TMP/forged" "$TRUST" artifact)"

echo "== 7. denied seal (KSR-83) refused in scientific mode =="
expect "denied_seal_refused" 1 "$(run "$DENIED" "$TRUST" scientific)"

echo "== 8. verifier does not import or trust bundle code =="
if grep -qE '^import|^from' "$HERE/fail_closed_verify.py" && grep -qE 'ksr.*verify_offline|exec\(|importlib' "$HERE/fail_closed_verify.py"; then
  echo "FAIL no_bundle_code_import"; fail=$((fail+1))
else
  echo "PASS no_bundle_code_import"; pass=$((pass+1))
fi

echo
echo "RESULT: $pass passed, $fail failed"
[ "$fail" -eq 0 ]
