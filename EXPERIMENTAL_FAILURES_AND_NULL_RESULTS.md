# CAIN-42 — Experimental Failures and Null Results

**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Disclosure date:** 2026-12-11

Failures are first-class evidence. This file lists the negative results, nulls,
blocked tests, partial results and known defects that bound the positive claims.
It is intentionally not buried in an appendix.

---

## 1. Summary table

| Domain | Result | Status |
|---|---|---|
| Second-order meta-improvement | No gain at equal compute | **FAILED** |
| Generational compounding | Negative slope in KSR-83; null in KSR-92 | **FAILED / NULL** |
| Cross-domain transfer | Negative in KSR-83; underpowered in KSR-92 | **FAILED / UNDERPOWERED** |
| "Not compute" claim | 2× control at least as good | **FAILED** |
| Cost efficiency | Worse than frozen baseline | **FAILED** |
| Failure memory | No incremental benefit | **NULL** |
| Strong task-specific search | No advantage | **INFORMATIVE_NULL** |
| Human-designed shared model | No advantage | **INFORMATIVE_NULL** |
| Reliability | False-ID 1.43% vs ≤1% | **FAILED** |
| Held-out generalisation | 23.75% exact accuracy | **WEAK** |
| Cross-generation instrument | Recursive meta worse than inheritance | **NEGATIVE** |
| 40-seed rerun determinism | 6 deviations in one null control | **PARTIAL** |
| KSR-81R artifact identity | Report/bundle mismatch | **DEFECT** |
| Claimed KSR-81R commit | Not found | **PROVENANCE FAILURE** |
| Self-consistent forgery | Accepted | **SECURITY FAILURE** |

---

## 2. KSR-81R

### 2.1 Second-order gain fails at equal compute

The original report claimed the recursive arm beat 2× and 3× "compute-matched"
controls. The controls **reset their library every generation**, so they were
no-inheritance controls, not compute-matched controls. The missing control was
run in KSR-143R phase 2b on 40 fresh seeds (3000–3039), with the library kept:

| Contrast | Result | Decision |
|---|---|---|
| FULL vs FROZEN_META_3X (1.001× FULL compute) | **+0.0433** (95% CI +0.0208 to +0.0659), p=0.00038 | `SIGNIFICANT_BELOW_SESOI` (SESOI 0.05) |
| FULL vs FROZEN_META_4X (1.162× FULL compute) | **−0.0067** (−0.0325 to +0.0191), p=0.604 | `INFORMATIVE_NULL` |
| Transfer at equal compute | +0.0550 (0.0211 to 0.0889), p=0.0022 | CONFIRMED, secondary |

**Verdict:** `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`.

Consequence: KSR-81R claims **P7, P8 and P13** are not evidence of recursion.
They compare against controls that throw away the learned library. The original
"14/14" count is a count of statistical gates, not of surviving scientific
claims.

### 2.2 A human-designed meta setting wins with a quarter of the compute

| Arm | Solve rate | Total eval_ops |
|---|---:|---:|
| `FULL_RECURSIVE_META` | 0.726 | 26,715 |
| `HUMAN_DESIGNED_META` | **0.767** | **6,560** |

The recursive arm does not beat a strong hand-engineered static configuration.
It converges to roughly match it at much higher cost.

### 2.3 Failure memory is a null

| Contrast | Result | p |
|---|---:|---:|
| FULL vs `SHUFFLED_FAILURE_MEMORY` | −0.023 (−0.052 to +0.007) | 0.129 |
| FULL vs `NO_FAILURE_MEMORY` | −0.003 (−0.039 to +0.034) | 0.891 |

Shuffled or absent failure memory does as well as real failure memory once
probes and fail-fast screening are active. The tabular memory pathway is a null.

### 2.4 Cost efficiency is worse per invention than the frozen baseline

`FULL` spends **493.8** eval_ops per validated invention; the frozen baseline
spends **829.7**. That is a 40.5% reduction **per invention**, but total compute
is **higher** (26,715 vs 12,532). Calling this "compute efficiency" without the
qualifier is misleading. The human baseline spends **250** ops per invention.

### 2.5 Six secondary-control deviations

The 40-seed rerun reports **6** deviations outside tolerance, all in
`SHUFFLED_FAILURE_MEMORY`:

- the arm uses Python's randomised string hash in its failure-memory index;
- `eval_ops_total` varies by roughly 0.1–0.3% across processes;
- solve rate and invention count are invariant in the demonstrated seed;
- the deviation is confined to a **null control** and does not change a primary
  contrast;
- the operator's own clean run shows the same 6;
- the correct determinism statement is **15/16 arms bit-identical**, not 15/15.

This is disclosed, not suppressed. It is still a reproducibility defect for the
arm in question.

### 2.6 The 40-seed rerun is unverified

`clawx-site/ksr81r-rerun.json` records:

- 40/40 seeds, 14/14 primary, 2/2 structural, 15/15 deterministic arms;
- device: Android/Termux, separate from CAIN servers;
- evidence held: a terminal log supplied by FIRME AI CORPORATION;
- not held: the reviewer's signed report, raw output files, confirmation of who
  ran it, and confirmation of independence.

**Classification:** UNVERIFIED. It is a same-frozen-code rerun, not a new
implementation and not an independent replication.

### 2.7 Artifact identity defect

| Item | Report | Current bundle |
|---|---|---|
| Manifest entries | 65 | **66** |
| Merkle root | `dce72f5cd62f04e9…` | `b1b436f131f69e78…` |
| Offline verifier | 15/15 | **15/15** |

The current bundle verifies, but its own verification report describes different
bytes. The frozen artifact identity is inconsistent. A reviewer cannot tell
which byte state the report was written against.

### 2.8 Claimed commit does not exist

`a33ac0a48b125eaa810ad86d9411a6718c3bc6f0` is the commit named in the mandate
and in some KSR-81R provenance text. It is not in the local repository, not on
the remote (`git fetch` → "not our ref"), and not on GitHub (HTTP 422, "No
commit found for SHA"). The run cannot be pinned to that SHA.

---

## 3. KSR-83

### 3.1 Second-order meta-improvement: blocked, not passed

The design calibrated two procedure spaces before the freeze:

| Space | Size | LOSO policy − best fixed | Hindsight ceiling − best fixed |
|---|---:|---:|---:|
| completion × pooling (KSR-82) | 8 | −0.0031 | +0.027 |
| completion × probe allocation (KSR-83) | 16 | **+0.0069** | +0.0173 |

The threshold for a licensed confirmatory meta test was **+0.10**. Both spaces
failed. H3 and H4 were **preregistered as BLOCKED** and reported only as
secondary. Running them would have produced 0.000 by construction, which is not
evidence.

The secondary H3 contrast is **−0.021** (p=0.63), consistent with the null. It
is not evidence for or against second-order improvement.

### 3.2 "Not compute" claim fails

| Contrast | Result | p |
|---|---:|---:|
| FULL vs `COMPUTE_2X_NONRECURSIVE` | **−0.089** (−0.191 to +0.014) | 0.086 |
| FULL | 0.441 | — |
| 2× control | **0.530** | — |

Twice the invention attempts, with no meta-selection, was at least as good. The
preregistered "not compute" claim is **not established**. This weakens any
attribution of the gain to the recursive machinery specifically.

### 3.3 Far transfer fails

| Contrast | Result | p |
|---|---:|---:|
| FULL vs `META_FROZEN_BEST` (far transfer) | **−0.047** (−0.144 to +0.050) | 0.319 |
| FULL far transfer | 0.544 | — |
| Frozen far transfer | 0.591 | — |

The transfer signal is weak and near the floor. H6 is reported but is not a
strong generalisation claim.

### 3.4 Generational compounding fails (negative)

| Contrast | Result | 95% CI |
|---|---:|---|
| H7a late − early | **−0.225** | −0.284 to −0.166 |
| H7b late − early vs reset | +0.020 | −0.072 to +0.111 |

The curve goes **down**, not up. Later generations do not accelerate. H7a is
significantly negative; H7b is a null. Compounding is **FAILED**.

### 3.5 Cost per admitted primitive fails

| Metric | Value | Rule | Verdict |
|---|---:|---|---|
| Cost ratio vs frozen best | **1.143** | ≤0.8 | **FAIL** |

The probing policy buys evidence that does not pay for itself at this budget.

### 3.6 The shuffled-memory control did not isolate the intended pathway

H2b FULL vs `SHUFFLED_FAILURE_MEMORY`: **+0.016** (p=0.71). The control only
corrupts the *pooled* evidence; the lead task's own labels remain intact, and
pooling is attempted only when the merged table has at least two overlapping
cells. It therefore perturbs a secondary pathway and does not isolate "learning
from the right failure". H2a (random argument-pair diagnosis) is the
load-bearing control.

### 3.7 Seal history

- Review-time bundle: `OMEGA-000002051`, **DENIED** (four presentation files
  were present but unlisted).
- Canonical bundle after the 2026-12-07 packaging fix:
  `OMEGA-000002072`, **ALLOWED**.
- The scientific record files were unchanged; the old DENIED seal is archived,
  not erased.
- The independent-review package deliberately preserves the DENIED review-time
  state and returns `PARTIAL`.

A denial is not an approval. An approval is not independent review.

### 3.8 Host load

Runtime and cost are inflated by external host load (load average > 40 during
the run). No result depends on it, but timing/cost numbers are not a quiet-host
measurement.

---

## 4. KSR-92

### 4.1 The headline second-order test is an informative null

| Test | Result | p / Holm | Decision |
|---|---:|---|---|
| H8 FULL vs `FROZEN_DISCOVERY` | **+0.0091** (−0.0009 to +0.0192) | 0.071 / 0.710 | `INFORMATIVE_NULL` |

The t interval includes zero. A percentile bootstrap interval slightly excludes
zero, but the preregistered method is the t test, so the claim stays **not
demonstrated**. This discrepancy is disclosed rather than cherry-picked.

### 4.2 Compounding is null or underpowered

| Test | Result | Decision |
|---|---:|---|
| H10 vs compute-matched non-recursive | −0.00035 (−0.0078 to +0.0071) | `INFORMATIVE_NULL` |
| H11 within-lineage | +0.0082 (−0.0123 to +0.0286) | `UNDERPOWERED` |

### 4.3 Cross-domain transfer is underpowered

| Test | Result | Decision |
|---|---:|---|
| H12 vs task-specific | +0.0021 (−0.0236 to +0.0278) | `UNDERPOWERED` |

### 4.4 No advantage over strong per-task search or a human model

| Test | Result | Decision |
|---|---:|---|
| H2 vs `TASK_SPECIFIC_FIT` | +0.0025 (−0.0052 to +0.0102) | `INFORMATIVE_NULL` |
| H3 vs `HUMAN_SHARED_MODEL` | −0.0018 (−0.0108 to +0.0072) | `INFORMATIVE_NULL` |
| H5 vs `NO_LATENT_MAPPING` | −0.0045 (−0.0123 to +0.0032) | `INFORMATIVE_NULL` |
| H6 vs `NO_SYMMETRY_SEARCH` | 0.0000 | `IDENTICAL` |

The reusable mechanism is not better than a strong per-task search or a
human-designed shared model. The confirmed effects are against weaker controls
(no sharing, no invariance learning, random shared).

### 4.5 Below-SESOI "significant" result

H9 vs `RESET_DISCOVERY`: **+0.0157**, p=0.00054, Holm 0.0065. The p-value is
small, but the effect is **below the preregistered SESOI of 0.02**. It is
classified `SIGNIFICANT_BELOW_SESOI`, not "confirmed". Statistical significance
is not practical significance.

### 4.6 Reliability gate fails

| Metric | Value | Gate | Verdict |
|---|---:|---|---|
| False-identification rate | **1.43%** | ≤1% | **FAIL** |

### 4.7 Shared-operator identity fails

| Group | Same-orbit pair rate | Chance | z |
|---|---:|---:|---:|
| G0 identity | 0.0 | 0.000401 | −1.267 |
| G1 output affine | 0.00075 | 0.001609 | −1.355 |
| G2 separate affine + swap | 0.13575 | 0.140843 | −0.926 |
| G3 AGL(2,5)+output | 0.35475 | 0.37382 | −2.493 |

No shared operator exists across tasks. Two of KSR-91's four "distinct"
operators are the same hidden operator in different coordinate systems; that is
a coordinate artifact, not shared identity.

### 4.8 Phase 0 discrepancies (disclosed by KSR-92 itself)

- KSR-91 Part B output exists without its generating code.
- KSR-89 publishes `INTERNAL_BREAKTHROUGH` while its own identity record shows
  shared identity 0/3 and a falling held-out curve; its manifest fails 2 of 17
  own checks.
- KSR-91 was never added to the public front.
- KSR-90's 0/8 oracle-projection and 0/8 oracle-affine results are not produced
  by the re-executed script.

These are historical discrepancies preserved in `KSR92_PHASE0.json`, not
silently fixed.

---

## 5. Independent-review package

### 5.1 Phase 3 factorial gap

| Cell | Status |
|---|---|
| FROZEN, RESET, RANDOM, INHERITANCE, MULTIGENERATIONAL | PRESENT |
| ADAPTIVE, NO-META, NO-TRANSFER, RECURSIVE-META | APPROXIMATE / PRESENT |
| **SINGLE-GENERATION** | **MISSING** |

9 of 10 cells are present or approximate. The missing cell is a requirement for
the next experiment, not a result to invent.

### 5.2 Contamination scan is heuristic only

7/7 checks are clean, but the scan explicitly cannot prove:

- that the system never saw the held-out tasks;
- that the generator is unbiased;
- that near-duplicates are absent (the development log is not public);
- that the engine source is clean (it is not inspected).

A clean heuristic is not a contamination-free certificate.

### 5.3 Held-out benchmark is weak

| Metric | Value |
|---|---:|
| Tasks | 80 |
| Exact accuracy | **0.2375** |
| Wilson 95% CI | 0.158–0.341 |
| Points accuracy | 0.2375 |

This is a negative generalisation result for this solver on this task set. It
does not support a claim of broad capability.

### 5.4 Reviewer-owned cross-generation instrument is negative for RSI

| Hypothesis | Result | Decision |
|---|---:|---|
| H1 inheritance vs reset | **+0.299** | CONFIRMED |
| H2 adaptive vs random | **+0.261** | CONFIRMED |
| H3 late vs early inheritance | **−0.128** | NEGATIVE |
| H4 recursive meta vs inheritance | **−0.456** | NEGATIVE |

`RECURSIVE_META` overall success is **0.0898**, far below `INHERITANCE`
(0.5013) and `SINGLE_GENERATION` (0.6699). The reviewer-owned instrument supports
first-order inheritance and rejects second-order RSI. This is not a CAIN
experiment; it is evidence about the instrument, not about CAIN's engine.

### 5.5 Reviewer verifier tamper suite: Q accepted

18/18 tests pass, 16/16 attacks rejected, but **Q** (a fully self-consistent
forgery signed with a pinned TEST key) returns **PASS** by design. That is the
same structural limit as T6, expressed at the signature layer.

---

## 6. External review

### 6.1 Independence is not established

`reviewer_independence_verified: false`. The reviewer account was created
2026-12-07; its public repositories are forks of cainstudio repositories; the
fork commits are CAIN-authored; the third-party-auditor repository is empty; no
COI declaration or payment receipt is published; the review was paid $500.

### 6.2 Most checks are presence checks

Of 165 logged checks:

- **99** are `verify_packaging.py` entries;
- **91** of those print "3 required files, 0 manifest hashes" — they check only
  that `README.md`, `LICENSE` and `SECURITY.md` exist;
- the packaging verifier accepts **manifest deletion** and **manifest
  truncation** and still prints PASS;
- a seeded 25-repo sample of the 783 uncovered repositories contains failures
  and an unavailable verifier (`cain42-ksr109`: HTTP 404).

"165 verifier passes" is technically true and materially weaker than it reads.

### 6.3 Three private scripts are not verified

The record asserts 3 private-source/monorepo scripts are gated. Neither the
attestation nor the audit log names them, and every scope line says
`0 private-monorepo/gated skipped`. They are **not passed**; they are unknown.

### 6.4 Exact replay is impossible

The 2026-12-08 record has no per-repository commit pins. The checks can only be
replayed against current HEAD, not the bytes reviewed. `COMMIT_PINS.json` fixes
this going forward but cannot retroactively prove the original run.

---

## 7. Security failures

| ID | Failure | Evidence |
|---|---|---|
| SEC-F1 | Self-consistent forgery accepted | T6, reproduced 2026-12-11 |
| SEC-F2 | Claim gate passes after forgery acceptance | T6/T7 summary |
| SEC-F3 | Signing-authority provenance not checked | `cain_verify.py`; 2026-12-09 audit |
| SEC-F4 | Key pin is circular (inside the artifact repository) | `pinned_keys.json` `external_pinning: false` |
| SEC-F5 | Record-level PASS can be read as scientific PASS | verifier output and site wording |
| SEC-F6 | Presence-only checks inflate the external review count | 91/165 |

Details and repair: `ADVERSARIAL_SECURITY_FINDINGS.md`.

---

## 8. Known defects and provenance problems

| ID | Defect | Status |
|---|---|---|
| DEF-1 | Claimed KSR-81R commit `a33ac0a…` does not exist | OPEN |
| DEF-2 | KSR-81R verification report (65 entries, `dce72f5c…`) does not match the bundle (66, `b1b436f1…`) | OPEN |
| DEF-3 | KSR-81R 40-seed rerun logs and signed report not held | OPEN |
| DEF-4 | `SHUFFLED_FAILURE_MEMORY` hash-seed nondeterminism | DISCLOSED, not fixed |
| DEF-5 | KSR-83 review bundle carries DENIED seal 2051 while canonical carries ALLOWED 2072 | DISCLOSED, both preserved |
| DEF-6 | KSR-83 engine source withheld | OPEN (IP policy) |
| DEF-7 | KSR-92 engine source withheld | OPEN (IP policy) |
| DEF-8 | Held-out generator not independently specified | OPEN |
| DEF-9 | Dual-TSA anchors are review-time, not pre-run | OPEN |
| DEF-10 | Reviewer kit `reviewer_kit_rsi4` cannot run as shipped (no `MANIFEST.json`/bundles in the directory) | OPEN |
| DEF-11 | KSR-81R Android adversarial suite blocked (`os.link` unavailable) | BLOCKED |

---

## 9. What would overturn the positive claims

The strongest positive claims (KSR-83 H1a/H1b/H2a; KSR-92 H1/H4/H7c) would be
overturned by:

1. an independent reimplementation that fails to reproduce the effect on fresh
   tasks;
2. evidence that the held-out tasks were used during development;
3. a coding error in the raw-row recomputation that changes the sign or the
   SESOI decision;
4. a demonstration that the effect is an artifact of the constructed substrate
   and does not survive a pre-registered external task family.

None of these has been demonstrated. None can be ruled out from the record
alone.

---

## 10. Bottom line on failures

The programme's own negative results are the strongest reason to trust its
positive ones: it publishes the failed controls, the nulls, the denied seal and
the negative slopes. But the negative results also bound the claim. The correct
summary is:

> **First-order, constructed-substrate improvement is supported. Second-order
> recursive self-improvement, generational compounding, cross-domain transfer,
> broad generalisation and independent replication are not established.**
