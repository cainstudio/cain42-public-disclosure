# CAIN-42 — Public Verification Guide

**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Disclosure date:** 2026-12-11

This guide lets an outside party check the published CAIN-42 evidence without
trusting CAIN's evaluator. It distinguishes **artifact integrity**, **record-level
recomputation**, **fresh reproduction** and **independent replication**. They are
not the same thing.

---

## 1. What you need

- Python **3.10+** (tested here on 3.14.4).
- For manifest/Merkle/statistics checks: standard library only.
- For signature/seal checks: `cryptography` (tested 50.0.2; the reviewer used
  51.0.0 on Termux aarch64).
- `openssl` for the RFC 3161 timestamp check.
- About 50 MB of temporary space.
- No network access for the offline checks.
- No CAIN package import, no API key, no private key.

Optional isolated environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -V
pip install cryptography
```

Record your exact versions. A verification result without an environment is not
reproducible.

---

## 2. One-command checks

From a clone of `cain-42-independent-review`:

```bash
./setup.sh
```

Expected high-level output:

```
KSR-83  records: 22/22 checks
KSR-92  records: 15/15 checks
independent re-analysis: all published contrasts reproduce
Phase 3 factorial: 9/10 cells present or approximate; SINGLE-GENERATION missing
tamper suite: 4/4 partial tampering rejected; self-consistent forgery accepted (documented)
calibration: type-I near nominal; optional stopping inflates FPR
```

If any hash or statistic fails, `setup.sh` exits non-zero.

---

## 3. Step-by-step

### 3.1 KSR-83 record

```bash
cd cain-42-independent-review/evidence/ksr83
python3 -I verify_ksr83_offline.py .
```

Expected: `22/22 checks passed`.

What it checks:

- manifest hashes and no unlisted files;
- Merkle root;
- preregistration hash;
- raw coverage of every arm × seed and every generation;
- every primary contrast recomputed from raw rows;
- Holm correction and the pass rule;
- H1a invention count, the meta gate and the verdict logic;
- cost totals, zero API spend and the status line.

What it does **not** check: the engine, the task generator, external novelty, or
whether a self-consistent record is true.

### 3.2 KSR-92 record

```bash
cd cain-42-independent-review/evidence/ksr92
python3 -I verify_ksr92_offline.py .
```

Expected: `15/15 checks passed`.

Adds: 260 lineages, per-seed metrics, every paired t-test with Holm, decision
classes, reliability, operator orbits under four symmetry groups, the salt
commitment and the verdict logic.

### 3.3 KSR-81R record

```bash
cd clawx-site/evidence/ksr81r-autonomous-invention-meta-improvement-2026-12-06
python3 -I verify_ksr81r_offline.py
```

Expected: `SUMMARY: 15/15 checks passed -> VERIFIED`.

**Caveat:** the current bundle has **66** manifest entries and Merkle
`b1b436f131f69e78…`. The published `KSR81R_VERIFICATION_REPORT.md` says **65**
and `dce72f5cd62f04e9…`. The bytes verify; the report is stale. Record both.

### 3.4 Independent reanalysis

```bash
cd cain-42-independent-review
python3 analysis/reanalyse_ksr.py
```

Expected: all KSR-83 means/p and all KSR-92 means/p/decision classes match within
`2e-6` (KSR-92 is rounded to six decimals).

This is a **separate code path**, not the vendor verifier. It is still operated
by the vendor; it is not an unaffiliated reanalysis.

### 3.5 Chain verification

```bash
python3 verification/verify_chain.py
```

Expected:

```json
{"all_required_checks_pass": true, "n_checks": 42, "failures": []}
```

This checks infrastructure, seal/verdict binding and claim hygiene. It is not a
scientific result.

### 3.6 Tamper suites

```bash
# Record-level: reproduces the accepted-forgery finding
python3 adversarial/tamper_suite.py
cat adversarial/TAMPER_TEST_RESULTS.json

# Attested: 16 attacks + 2 controls
python3 verifier/tamper_suite.py
```

Expected record-level summary:

```json
{"tests": 7, "passed": 6, "tamper_detected": 4,
 "self_consistent_forgery_accepted": true, "claim_gate_passes": true}
```

Expected attested summary: `18/18 passed, 16/16 attacks rejected`. **Q** (a
forgery signed with a pinned TEST key) returns PASS by design.

The suites write only inside a temporary copy; the sealed evidence is not
modified.

### 3.7 Attested bundles

```bash
python3 -I verifier/cain_verify.py evidence/ksr92-attested \
  --keys verifier/pinned_keys.json --require-signature --require-seal
# PASS (exit 0)

python3 -I verifier/cain_verify.py evidence/ksr83-attested \
  --keys verifier/pinned_keys.json --require-signature --require-seal
# PARTIAL (exit 3): DENIED seal preserved
```

KSR-83's review-time seal is `OMEGA-000002051` DENIED. The canonical bundle now
carries `OMEGA-000002072` ALLOWED after a packaging fix. Both are preserved.

### 3.8 Dual-TSA timestamps

```bash
python3 anchors/verify_rfc3161.py
```

Expected: 11/11 checks, `Verification: OK` for DigiCert and Sectigo, timestamps
`2026-12-07 11:53:57Z` and `11:53:58Z`.

Manual:

```bash
openssl ts -verify -data anchors/rfc3161/ANCHOR_MANIFEST.json \
  -in anchors/rfc3161/digicert.tsr -CAfile /etc/ssl/certs/ca-certificates.crt
openssl ts -verify -data anchors/rfc3161/ANCHOR_MANIFEST.json \
  -in anchors/rfc3161/sectigo.tsr -CAfile /etc/ssl/certs/ca-certificates.crt
```

This proves the anchored files existed at that UTC time. It does **not** prove
the experiments were run correctly or that preregistrations preceded runs.

### 3.9 Fail-closed remediation

```bash
cd /path/to/remediation-worktree
CAIN_IR=/path/to/cain-42-independent-review ./remediation/run_tests.sh
```

Expected: `RESULT: 8 passed, 0 failed`, including
`self_consistent_forgery_refused`.

This is a prototype on branch `cain42-fail-closed-remediation`
(commit `7927665bb…`). It is not deployed on the main evidence path.

### 3.10 Reviewer-owned cross-generation instrument

```bash
cd cain-42-independent-review
python3 benchmarks/crossgen/crossgen_harness.py
```

Expected: H1 inheritance and H2 adaptive confirmed; H3 late-vs-early and H4
recursive-meta negative. This is a reviewer-owned synthetic instrument, not a
CAIN experiment.

### 3.11 Held-out commitment

```bash
sha256sum benchmarks/heldout/run-2026-12-07/hidden_answers.jsonl
# dfaad836dc028ef6df1de845fa5937722047e19a662522495c09047adb933610
cat benchmarks/heldout/run-2026-12-07/SCORE.json
```

The commitment matches. The score is **0.2375** exact accuracy on 80 tasks
(Wilson 95% 0.158–0.341). The commitment proves the file existed before
scoring; it does not prove the tasks were never seen.

---

## 4. What each check proves

| Check | Proves | Does not prove |
|---|---|---|
| Manifest hash | Bytes unchanged relative to the manifest | That the manifest is honest |
| Merkle root | Manifest is internally consistent | That the root is externally anchored |
| Preregistration hash | The prereg file matches the record | That it was frozen before the run |
| Salt commitment | The revealed salt matches the commitment | That the run used it |
| Offline statistics | Arithmetic from published rows | That the rows are real |
| Signature | Holder of the pinned key signed the payload | Independence or truth |
| OMEGA seal | Integrity/verdict at sealing time | Scientific truth |
| RFC 3161 | Files existed at the TSA time | Pre-run ordering or truth |
| Tamper suite | The verifier rejects the tested mutations | That all attacks are covered |
| Chain 42/42 | The package's own checks pass | Independent review |
| Held-out score | Solver performance on that task set | General capability |

---

## 5. Expected outputs (copy these into your report)

| Command | Expected |
|---|---|
| `verify_ksr81r_offline.py` | `15/15 checks passed -> VERIFIED` |
| `verify_ksr83_offline.py .` | `22/22 checks passed` |
| `verify_ksr92_offline.py .` | `15/15 checks passed` |
| `verification/verify_chain.py` | `42/42`, `all_required_checks_pass: true` |
| `verifier/tamper_suite.py` | `18/18`, `16/16` attacks rejected |
| `adversarial/tamper_suite.py` | `7` tests, `6` passed, T6 accepted |
| `anchors/verify_rfc3161.py` | `11/11`, two `Verification: OK` |
| `analysis/reanalyse_ksr.py` | all means/p/decisions match |
| `remediation/run_tests.sh` | `8 passed, 0 failed` |
| held-out SHA-256 | `dfaad836…33610` |
| held-out exact accuracy | `0.2375` |

---

## 6. Integrity verification of this disclosure

Every file in this directory is listed in `SHA256SUMS.txt`. Verify:

```bash
cd CAIN42_PUBLIC_DISCLOSURE_2026-12-11
sha256sum -c SHA256SUMS.txt
```

The disclosure is self-contained. It cites exact source paths and commits. It
does not modify any sealed evidence.

---

## 7. If you find a discrepancy

1. Record your environment and the exact command.
2. Save the full stdout/stderr.
3. Compare to the expected value above.
4. Decide whether the discrepancy changes a **decision** or only a **number**.
5. Open a public issue with:
   - claim ID and source line;
   - command and output;
   - expected vs observed;
   - environment;
   - minimal reproduction.
6. Do not contact authors privately to resolve a scientific discrepancy.
7. Publish your result under your own control. A FAIL is as publishable as a
   PASS.

---

## 8. Reproducibility checklist

- [ ] Environment recorded (OS, arch, Python, packages).
- [ ] Exact commit SHA of the evidence repo.
- [ ] Exact commit SHA of the disclosure.
- [ ] Manifest, Merkle and prereg hashes recorded.
- [ ] All commands and outputs saved.
- [ ] Raw logs hashed.
- [ ] Statistics recomputed with your own code.
- [ ] Negative and null results checked.
- [ ] Signature/seal verified with an external trust root.
- [ ] Timestamps verified offline.
- [ ] "What I did not verify" written.
- [ ] COI declaration signed (if claiming independence).
- [ ] Report signed with your own key (if claiming independence).

---

## 9. Known pitfalls

1. **Do not run the tamper suites in place.** They write output files. Copy the
   package first; the sealed evidence must not be modified.
2. **Do not trust `pinned_keys.json` just because it is in the clone.** It is the
   vendor's pin. Publish the fingerprints you observed and compare with an
   independent source.
3. **Do not treat `PASS` as truth.** The record-level verifier accepts a
   self-consistent forgery.
4. **Do not treat `165/165` as 165 meaningful checks.** 91 are presence-only.
5. **Do not treat the 40-seed rerun as independent.** The logs are vendor-held.
6. **Do not treat the DENIED seal as a failure of the science or the ALLOWED
   seal as approval.** A seal is an integrity record.
7. **Do not average the levels.** Record-level verification, fresh reproduction
   and independent replication are separate rows, never one score.
8. **Do not use `python3` with site packages if you want isolation.** Use
   `python3 -I` where the guide says so.

---

## 10. Minimum report template

```
Reviewer:
Affiliation:            (or "none")
Independence claim:     (yes/no, with COI)
Environment:
Commit reviewed:
Commands run:
Raw logs (SHA-256):
Results per check:
  KSR-81R:
  KSR-83:
  KSR-92:
  chain:
  tamper:
  timestamps:
  held-out:
  remediation:
Discrepancies:
What I did NOT verify:
Signature:
Public key:
Date:
```

Publish it where you control it. The vendor may publish a response beside it,
not inside it.
