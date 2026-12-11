# Fail-closed verification remediation (prototype)

**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`

This branch is a **separate remediation branch**. It does not modify, re-seal or
overwrite any historical evidence bundle. It adds a stricter verifier and a
regression suite that demonstrates the defect and the repair.

## Defect being repaired

The record-level verifier (`verify_ksr83_offline.py`, same structure as KSR-92)
accepts a bundle after an attacker rewrites the raw rows, the published
statistics, the manifest and the Merkle root. Reproduced on 2026-12-11:

```
tests: 7
passed: 6
tamper_detected: 4
self_consistent_forgery_accepted: true
claim_gate_passes: true
```

The accepted forgery is T6 in
`cain-42-independent-review/adversarial/TAMPER_TEST_RESULTS.json`. The reason is
structural, not a coding slip: the record-level verifier recomputes the
statistics from data supplied by the same party that supplies the manifest and
the claim. Integrity relative to a self-supplied root is not authenticity.

The attested verifier is stronger (it requires a pinned Ed25519 key), but its
own test Q shows that a forgery signed by a key that is pinned in the test trust
set is accepted. A key pin inside the same repository as the evidence is still a
circular anchor.

## What this verifier does differently

`remediation/fail_closed_verify.py`:

1. Requires a signature. A missing `SIGNATURES.json` is a failure, not a
   `PARTIAL`.
2. Loads keys only from a caller-supplied trust root, and refuses a trust root
   that lives inside the bundle under test.
3. Rejects symlinks, duplicate manifest entries, path traversal, unlisted
   payload files, missing files and hash mismatches.
4. Requires the manifest, Merkle root, `INDEX.json` file list, per-file hashes
   and signature payload to agree.
5. Requires the seal root to match the recomputed root and the verdict to be
   `ALLOWED`.
6. In `--mode scientific`, additionally requires:
   - a signer key marked `independent: true` in the external trust root;
   - the exact seal bytes anchored in the external trust root;
   - an external RFC 3161-style timestamp commitment that binds the Merkle root.

If any of those is absent, the scientific-claim verdict is **FAIL**, not PASS.

## Regression results (2026-12-11)

```
PASS clean_artifact
PASS clean_scientific_refused          # no independent signer / TSA anchor
PASS trust_root_inside_refused
PASS missing_signature_refused
PASS stale_manifest_refused
PASS self_consistent_forgery_refused   # raw+stats+manifest+Merkle rebuilt
PASS denied_seal_refused               # KSR-83 review bundle has a DENIED seal
PASS no_bundle_code_import
RESULT: 8 passed, 0 failed
```

Run:

```bash
CAIN_IR=/path/to/cain-42-independent-review ./remediation/run_tests.sh
```

## Residual risk (not repaired by cryptography)

- A holder of the operator key can still sign a false record. The scientific
  mode therefore refuses a single operator signature; it needs an independent
  signer and an external timestamp. No such signature exists today.
- The trust root in this branch is an **example**, not a community-pinned root.
  It was created from the operator's published key so the clean artifact case
  can be tested. It is not independent.
- This verifier cannot prove that an experiment was run correctly, that a task
  generator was not contaminated, or that a result generalises. Those require
  independent execution and independent task generation.
- A verifier pass remains **artifact integrity under policy**, not scientific
  truth.

## Files

- `fail_closed_verify.py` — the verifier.
- `trust_root.example.json` — example external root (operator key only).
- `run_tests.sh` — mutation and negative-test suite.

## Disclosure boundary

This branch is a prototype and a public demonstration. It must not be cited as
an independent audit, a scientific validation, or a repair of already-published
seals. The historical evidence and seals are unchanged.
