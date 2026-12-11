# CAIN-42 — Claims and Limitations

**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Disclosure date:** 2026-12-11
**Audit commit:** `19c08b36156357f66a409dc19f1e1cc9d40d5848`

This file is the public claim register. Every claim has a classification, the
evidence that supports it, the exact source, and the limitation that prevents a
higher classification.

---

## 1. Classification rules

A claim may be assigned a class only if it satisfies that class's evidence
requirement. A higher class is never inferred from a lower one.

| # | Class | Minimum evidence required |
|---|---|---|
| 1 | **VERIFIED ARTIFACT INTEGRITY** | An independent recomputation (by the checker running now) of the manifest hashes, Merkle root and binder, plus the applicable seal/signature checks. Proves bytes, not truth. |
| 2 | **SUCCESSFUL FRESH REPRODUCTION** | The same frozen source re-executed on fresh seeds or a fresh process with the documented expected outputs, and the result matches within a stated tolerance. Does not require independence, but must not be called independent. |
| 3 | **INDEPENDENT OFFLINE REANALYSIS** | An unaffiliated party recomputes the statistics from published raw rows with their own code, under a signed report and a published COI declaration. |
| 4 | **INDEPENDENT LIVE-ENGINE REPRODUCTION** | An unaffiliated party executes the engine (or a full reimplementation) on a fresh environment and obtains the documented result. |
| 5 | **INDEPENDENT SCIENTIFIC REPLICATION** | An unaffiliated party runs a preregistered protocol with an independent generator and scorer, on fresh seeds/tasks, and publishes a signed result. |
| 6 | **SUPPORTED PRELIMINARY FINDING** | A preregistered internal contrast passed its stated decision rule on a constructed substrate, with the limitations disclosed. Not independent. |
| 7 | **NOT ESTABLISHED** | The claim is neither supported nor refuted by the available evidence. |
| 8 | **FAILED** | A preregistered test ran and did not meet its decision rule. |
| 9 | **BLOCKED** | A test could not be run for a disclosed reason (preregistered block, withheld source, missing platform capability). |
| 10 | **UNVERIFIED** | Evidence is asserted in a document or supplied by an interested party but could not be checked here. |

**Conversions that are forbidden in this register:**

- offline verification → independent scientific replication;
- successful reproduction → proof of AGI;
- passing integrity checks → proof that every hypothesis passed;
- a signed attestation → proof of independent reviewer status;
- a cryptographic seal → proof of scientific truth;
- a paid review → independent review;
- a file-presence check → integrity verification;
- "14/14 contrasts" → "14/14 hypotheses established".

---

## 2. Programme-level claims

| ID | Claim | Class | Evidence | Exact source | Limitation |
|---|---|---|---|---|---|
| P-01 | CAIN-42 is an experimental AGI–RSI research programme with public evidence artifacts | **SUPPORTED PRELIMINARY FINDING** | repositories, bundles, verifiers, papers | `README.md`, `CAIN42_PUBLICATION_STATE.json` | self-description, not a capability claim |
| P-02 | AGI has been achieved | **NOT ESTABLISHED** | none | — | no general-intelligence test; constructed substrates only |
| P-03 | Recursive self-improvement is established | **NOT ESTABLISHED** | first-order inheritance only | KSR-83, KSR-92, KSR-143R | second-order gain +0.043 < 0.05 SESOI |
| P-04 | Level E has been achieved | **NOT ESTABLISHED** | none | — | no Level E instrument |
| P-05 | The system is universally secure | **NOT ESTABLISHED** | record-level tamper tests only | `adversarial/TAMPER_TEST_RESULTS.json` | T6 forgery accepted; no universal claim possible |
| P-06 | The programme publishes failures and negative results | **SUPPORTED PRELIMINARY FINDING** | failure registries, nulls, denied seal | `KSR83_FAILURES_AND_NULLS.md`, `KSR92_FINAL_REPORT.md` | self-published; no external audit of completeness |

---

## 3. KSR-81R claims

| ID | Claim | Class | Evidence | Source | Limitation |
|---|---|---|---|---|---|
| 81R-01 | The KSR-81R bundle is internally consistent | **VERIFIED ARTIFACT INTEGRITY** | 15/15 checks; 66 manifest entries; Merkle `b1b436f1…` | `clawx-site/evidence/ksr81r-…/verify_ksr81r_offline.py` | verification report says 65 entries / `dce72f5c…`; report is stale |
| 81R-02 | A 40-seed run (1000–1039) reproduced 14/14 primary and 2/2 structural claims | **UNVERIFIED** | reviewer-reported `ksr81r-rerun.json`; 40/40 seeds; 15/15 deterministic arms; 6 secondary deviations | `clawx-site/ksr81r-rerun.json`; `docs/investor/KSR81R_LIMITED_RSI_EVIDENCE_2026-12-11.md` | logs not held; no signed report; who ran it and independence unconfirmed |
| 81R-03 | The frozen engine replays 15/16 arms bit-identically on seeds 1000–1007 | **SUCCESSFUL FRESH REPRODUCTION** | 15/16 arms; 0 non-shuffled mismatches; 15 mismatches all in `SHUFFLED_FAILURE_MEMORY` | `publications/repos/cain42-ksr81r-engine-replay/KSR84_KSR81R_ENGINE_REPLAY.json` | same team, same frozen source; hash-seed nondeterminism in one null control |
| 81R-04 | The recursive meta arm beats the frozen arm on held-out tasks | **SUPPORTED PRELIMINARY FINDING** | 0.726 vs 0.530 (+0.196), Holm p=1.10e-14 | `KSR81R_FINAL_REPORT.md` | constructed micro-IR; primary contrast valid, but see 81R-06 |
| 81R-05 | The inventor-only and cross-domain contrasts pass | **SUPPORTED PRELIMINARY FINDING** | 0.863 vs 0.388; 0.593 vs 0.297 | same | one defined dynamic domain; no external judge |
| 81R-06 | The recursive arm beats compute-matched and larger-budget controls | **FAILED** | controls reset their library; KSR-143R equal-compute +0.0433 (< 0.05), 4× −0.0067 | `artifacts/ksr143r/KSR143R_PHASE2B_REPORT.json`; `reviewer_kit_rsi4/README.md` | original P7/P8/P13 are not recursion evidence |
| 81R-07 | The recursive arm beats a human-designed meta setting | **FAILED** | 0.726 vs 0.767; 26,715 vs 6,560 ops | `KSR81R_FINAL_REPORT.md` | human baseline is stronger at ~1/4 compute |
| 81R-08 | Failure memory improves performance | **FAILED / NULL** | shuffled 0.748, none 0.728, full 0.726 | same | tabular failure-memory null |
| 81R-09 | The claimed commit `a33ac0a…` pins the run | **UNVERIFIED** | local `git cat-file` fails; remote fetch "not our ref"; GitHub API 422 | this audit | commit does not exist at the named SHA |

---

## 4. KSR-83 claims

| ID | Claim | Class | Evidence | Source | Limitation |
|---|---|---|---|---|---|
| 83-01 | The KSR-83 bundle is internally consistent | **VERIFIED ARTIFACT INTEGRITY** | 22/22 checks | `verify_ksr83_offline.py` | review copy carries DENIED seal 2051; canonical copy 2072 ALLOWED |
| 83-02 | A certified out-of-closure primitive was admitted in 16/16 seeds | **SUPPORTED PRELIMINARY FINDING** | 16/16; threshold 90% | `KSR83_FINAL_REPORT.md`, `KSR83_STATISTICS.json` | finite algebras; novelty relative to the frozen clone |
| 83-03 | Inheritance is causal for held-out success | **SUPPORTED PRELIMINARY FINDING** | +0.398 (0.316–0.481), Holm 1.94e-07 | same | constructed substrate; engine withheld |
| 83-04 | Failure-directed diagnosis is causal | **SUPPORTED PRELIMINARY FINDING** | +0.435 (0.361–0.509), Holm 1.77e-08 | same | H2b null on the pooled-memory pathway |
| 83-05 | The gain is not explained by more compute | **FAILED** | H5 −0.089 (p=0.086); 2× control reached 0.530 vs 0.441 | same | direction is negative; claim not established |
| 83-06 | Far transfer beats frozen | **FAILED** | −0.047 (−0.144 to +0.050), p=0.319 | same | transfer is weak/near floor |
| 83-07 | Generations compound | **FAILED** | late−early −0.225 (−0.284 to −0.166) | same | measured negative slope |
| 83-08 | Second-order meta-improvement is demonstrated | **FAILED / BLOCKED** | headroom +0.0069 < 0.10; H3/H4 preregistered blocked; H3 −0.021 (p=0.63) | same | two procedure spaces show no headroom |
| 83-09 | Cost per admitted primitive improves | **FAILED** | 1.143 vs rule ≤0.8 | same | probing does not pay for itself |
| 83-10 | KSR-83 is an allowed sealed record | **VERIFIED ARTIFACT INTEGRITY** | canonical `OMEGA-000002072` ALLOWED; review copy `OMEGA-000002051` DENIED | `KSR83_OMEGA_SEAL.json` | seal status is not truth; both seals preserved |
| 83-11 | KSR-83 has external novelty validation | **NOT ESTABLISHED** | none | — | no blinded judge |
| 83-12 | KSR-83 has independent reproduction | **NOT ESTABLISHED** | 0 | — | engine withheld |

---

## 5. KSR-92 claims

| ID | Claim | Class | Evidence | Source | Limitation |
|---|---|---|---|---|---|
| 92-01 | The KSR-92 bundle is internally consistent | **VERIFIED ARTIFACT INTEGRITY** | 15/15; 15 files; Merkle `dfc7ff70…`; seal `OMEGA-000002065` ALLOWED | `verify_ksr92_offline.py` | seal integrity, not truth |
| 92-02 | Preregistration, salt commitment and Merkle root are bound | **VERIFIED ARTIFACT INTEGRITY** | prereg hash bound; `sha256(salt)=c206dc04…`; Merkle recomputed | `KSR92_PREREGISTRATION.json`, verifier | ordering vs run is operator-asserted |
| 92-03 | Reuse beats memorising each task | **SUPPORTED PRELIMINARY FINDING** | +0.8465 (0.8319–0.8612) → CONFIRMED | `KSR92_FINAL_REPORT.md` | constructed finite-field families |
| 92-04 | Invariance learning is causal | **SUPPORTED PRELIMINARY FINDING** | +0.6516 (0.6404–0.6628) → CONFIRMED | same | same |
| 92-05 | A random shared model is beaten | **SUPPORTED PRELIMINARY FINDING** | +0.0468 (0.0198–0.0737), Holm 0.0198 | same | modest effect |
| 92-06 | The mechanism beats strong task-specific search | **FAILED / NULL** | +0.0025, p=0.512 | same | INFORMATIVE_NULL |
| 92-07 | The mechanism beats a human-designed shared model | **FAILED / NULL** | −0.0018, p=0.678 | same | INFORMATIVE_NULL |
| 92-08 | Second-order recursive improvement | **FAILED / NULL** | +0.0091, p=0.071, Holm 0.710 | same | INFORMATIVE_NULL |
| 92-09 | Multigenerational compounding | **FAILED / NULL** | H10 −0.00035, p=0.922; H11 +0.0082, p=0.413 | same | INFORMATIVE_NULL / UNDERPOWERED |
| 92-10 | Cross-domain transfer | **FAILED / UNDERPOWERED** | H12 +0.0021, p=0.869 | same | UNDERPOWERED |
| 92-11 | Reliability meets the gate | **FAILED** | false-ID 1.43% vs ≤1% | same | reliability gate failed |
| 92-12 | Zero model calls / $0 API for this run | **SUPPORTED PRELIMINARY FINDING** | verifier `zero_model_calls`; cost ledger $0 | `KSR92_COST_LEDGER.json` | scope is this run only, not the whole programme |
| 92-13 | KSR-92 has independent reproduction | **NOT ESTABLISHED** | 0 | — | engine withheld |

---

## 6. Independent-review and external claims

| ID | Claim | Class | Evidence | Source | Limitation |
|---|---|---|---|---|---|
| IR-01 | The review package's full chain verifies | **VERIFIED ARTIFACT INTEGRITY** | 42/42 required checks | `verification/VERIFICATION_REPORT.json` | infrastructure, not science |
| IR-02 | Reanalysis reproduces every KSR-83/KSR-92 contrast | **VERIFIED ARTIFACT INTEGRITY** | all means/p/decisions match within tolerance | `analysis/REANALYSIS_RESULTS.json` | independent code path, same operator |
| IR-03 | Phase 3 factorial coverage | **SUPPORTED PRELIMINARY FINDING (gap report)** | 9/10 present/approx; `SINGLE-GENERATION` missing | `analysis/PHASE3_FACTORIAL_GAP.json` | reuse-only; no new run |
| IR-04 | Contamination scan is clean | **UNVERIFIED / HEURISTIC** | 7/7 checks clean | `adversarial/CONTAMINATION_SCAN.json` | generator internal; clean ≠ proof |
| IR-05 | Held-out benchmark was committed before scoring | **VERIFIED ARTIFACT INTEGRITY (commitment only)** | SHA-256 `dfaad836…`, created `2026-12-07T11:06:51Z` | `benchmarks/heldout/…/COMMITMENT.json` | does not prove the tasks were never seen |
| IR-06 | The model generalises to the held-out benchmark | **FAILED / WEAK** | exact accuracy 0.2375 (Wilson 0.158–0.341), 80 tasks | `benchmarks/heldout/…/SCORE.json` | low accuracy |
| IR-07 | The cross-generation instrument supports first-order inheritance | **SUPPORTED PRELIMINARY FINDING (reviewer instrument)** | H1 +0.299, H2 +0.261 | `benchmarks/crossgen/RESULTS.json` | reviewer-owned synthetic substrate, not CAIN evidence |
| IR-08 | The cross-generation instrument supports second-order RSI | **FAILED** | H4 −0.456; RECURSIVE_META 0.0898 | same | negative |
| IR-09 | External timestamps exist | **VERIFIED ARTIFACT INTEGRITY** | 11/11; DigiCert/Sectigo; 2026-12-07 11:53:57/58Z | `anchors/verify_rfc3161.py` | review-time only; not pre-run |
| IR-10 | The reviewer verifier rejects tampering | **VERIFIED ARTIFACT INTEGRITY** | 18/18; 16/16 attacks rejected | `verifier/TAMPER_TEST_RESULTS.json` | Q accepts a pinned TEST-key forgery by design |
| IR-11 | A self-consistent forgery can be detected | **FAILED** | T6 accepted 22/22 | `adversarial/TAMPER_TEST_RESULTS.json` | structural limit |
| IR-12 | The claim gate prevents false claims | **FAILED** | `claim_gate_passes: true` after T6 acceptance | same | only checks external-claim inflation |

---

## 7. External review claims

| ID | Claim | Class | Evidence | Source | Limitation |
|---|---|---|---|---|---|
| EX-01 | Amanda signed a scoped attestation | **VERIFIED ARTIFACT INTEGRITY (signature only)** | Ed25519 valid over canonical payload `4a1f125a…` | `ATTESTATION.md`, `EXTERNAL_REVIEW_STATUS.md` | signature ≠ independence ≠ truth |
| EX-02 | The reviewer is independent | **NOT ESTABLISHED** | `reviewer_independence_verified: false`; account created 2026-12-07; repos are forks; no COI/payment receipt | `REVIEW_STATUS.json` | paid $500; independence unproven |
| EX-03 | 47 deterministic offline checks were performed | **UNVERIFIED** | 3/3 packaging, 34/34 verifiers, 10/12 tamper, 10/10 KSR-84R, 15/16 arms, seeds 1000–1007 | 2026-12-07 attestation | signer-reported; environment not reproduced |
| EX-04 | 165 offline verifiers passed across 100 repos | **UNVERIFIED / WEAK** | 165/165 logged PASS; 91 are presence-only with 0 hashes; 3 private scripts unverified | 2026-12-08 attestation; 2026-12-09 audit | no commit pins; not reproduced bit-for-bit |
| EX-05 | The review establishes AGI or RSI | **NOT ESTABLISHED** | none | — | out of scope of the attestation |
| EX-06 | An independent live-engine reproduction exists | **NOT ESTABLISHED** | 0 | `EXTERNAL_REVIEW_STATUS.md` | source withheld |
| EX-07 | An independent scientific replication exists | **NOT ESTABLISHED** | 0 | `EXTERNAL_REVIEW_STATUS.md` | none |

---

## 8. Security claims

| ID | Claim | Class | Evidence | Source | Limitation |
|---|---|---|---|---|---|
| SEC-01 | Partial and accidental tampering is detected | **VERIFIED ARTIFACT INTEGRITY** | T2–T5 rejected | `adversarial/TAMPER_TEST_RESULTS.json` | only partial tampering |
| SEC-02 | A fully self-consistent forgery is rejected | **FAILED** | T6 accepted 22/22 | same | repaired only on the remediation branch |
| SEC-03 | The verifier checks the provenance of the signing authority | **FAILED** | key pin travels with the artifact; no DNS/Keybase/org binding; commits unsigned | `verifier/cain_verify.py`, 2026-12-09 audit | circular trust |
| SEC-04 | An attacker who controls the record can recompute internally consistent hashes | **CONFIRMED (security finding)** | T6 reproduction | this audit | raw + stats + manifest + Merkle all attacker-supplied |
| SEC-05 | The claim gate relies on attacker-controlled metadata | **CONFIRMED (security finding)** | T7 + T6 | same | gate checks claims, not truth |
| SEC-06 | The defect affects historical evidence | **NOT DEMONSTRATED** | historical seals/hashes unchanged; no evidence of past forgery | — | but historical records are not self-authenticating |
| SEC-07 | The defect affects only the verifier test scenario | **PARTIALLY TRUE** | T6 is a test; the same verifier is used for real bundles | same | the *class* of attack applies to any record-level bundle |
| SEC-08 | A fail-closed repair exists and is tested | **SUPPORTED PRELIMINARY FINDING (prototype)** | 8/8 tests pass on branch `cain42-fail-closed-remediation` | `remediation/README.md` | prototype, not deployed; single-key insider risk remains |

---

## 9. Global limitations

1. **Constructed substrates.** The strongest results are on finite algebras and
   micro-IR tasks, not open-world benchmarks.
2. **Withheld engines.** KSR-83 and KSR-92 engines are not public; only
   record-level recomputation is possible.
3. **Operator-controlled keys.** The trust anchor is not externally pinned.
4. **One host, one programme.** Common-mode and selection risks remain.
5. **No independent task generator.** Held-out status is asserted.
6. **No blinded novelty judge.** Novelty is exact but internal.
7. **No pre-run timestamps.** The dual-TSA anchors are review-time.
8. **Paid, non-independent review.** One signed scoped attestation.
9. **Zero independent replications.** None of any kind.
10. **Self-consistent forgery.** Record integrity is not truth.
11. **Stale KSR-81R report.** The current bundle has 66 entries / `b1b436f1…`;
    the report says 65 / `dce72f5c…`.
12. **Missing commit.** The named KSR-81R commit `a33ac0a…` does not exist.
13. **Unverified 40-seed rerun.** Raw logs, signed report and runner identity
    are not held.
14. **Reliability gate failure.** KSR-92 false-ID 1.43% vs ≤1%.
15. **Held-out accuracy 23.75%.** The reviewer-owned benchmark is weak.

---

## 10. What can be said publicly

Permitted:

- "CAIN-42 has limited, constructed-substrate evidence of first-order
  inheritance and bounded invention."
- "Its records are internally consistent and offline-verifiable."
- "Its strongest recursive claim did not exceed an equal-compute control by its
  own preregistered threshold."
- "One paid, scoped, offline artifact review was signed; independence is not
  established."
- "Independent replications: 0."

Not permitted without new evidence:

- "AGI achieved", "proven RSI", "Level E achieved".
- "Independently verified", "independently replicated", "fully verified".
- "Second-order self-improvement demonstrated".
- "Universal security", "tamper-proof".
- "165/165 verified" without disclosing that 91 are presence-only.
- "14/14 hypotheses established" (it is 14/14 contrasts, some invalidated as
  recursion evidence).
- "Compute-efficient" without saying "per invention; total compute is higher".
- "#1", "world's largest", or similar comparative claims.

---

## 11. Standing banner

> `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
>
> Paid, scoped offline review · independence NOT ESTABLISHED · artifact
> integrity only · does not validate AGI/RSI · independent replications: 0 ·
> live-engine reproductions: 0.
