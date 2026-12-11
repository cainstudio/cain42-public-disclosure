# CAIN-42 — Public Scientific Disclosure

**CAIN-42 · FIRME AI CORPORATION**
**Disclosure date:** 2026-12-11
**Audit commit (local):** `19c08b36156357f66a409dc19f1e1cc9d40d5848`
**Branch:** `cain42-2027-products`
**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`

> **The one-sentence finding.** CAIN-42 has built a substantial, unusually
> well-instrumented experimental programme around agent governance, evidence
> preservation, bounded invention and first-order inheritance; its strongest
> results reproduce at the record level, but its central recursive
> self-improvement claim does **not** survive an equal-compute control, no
> unaffiliated researcher has replicated it, and its record-level verifier
> accepts a fully self-consistent forgery.

This document is the public account. It is deliberately written so that the
negative and incomplete results are as easy to find as the positive ones.

---

## 1. What CAIN-42 is

CAIN-42 is an experimental research programme, not a product claim, that builds
and tests mechanisms for:

- **agent governance** — authorization boundaries, fail-closed execution,
  policy and authority checks;
- **evidence preservation** — manifests, Merkle roots, seals, attestations,
  timestamp anchors and public verifiers;
- **recursive improvement** — a system that changes its own search or discovery
  procedure across generations;
- **invention** — synthesis of executable primitives outside a frozen
  vocabulary;
- **inheritance** — carrying a learned mechanism into later generations;
- **transfer** — using a learned mechanism on unseen tasks or domains.

The programme publishes experiment bundles, raw rows, preregistrations,
statistics, verifiers, failures and negative results. The public claim is not
that CAIN-42 is generally intelligent. The claim is that it is a testbed whose
results can be checked, challenged and, where possible, reproduced.

### 1.1 The standing scientific status

| Capability | Status | Meaning |
|---|---|---|
| **AGI** | **NOT ESTABLISHED** | No result meets a general-intelligence bar. Constructed-substrate gains do not change this. |
| **RSI** | **EXPERIMENTAL** | First-order inheritance is supported on constructed substrates. Second-order meta-improvement and generational compounding are not demonstrated. |
| **Level E** | **NOT ESTABLISHED** | No Level E claim is made or supported by this record. |

These three lines are the only permitted headline declarations. They are not a
combined "PASS". Read them separately.

---

## 2. Plain-language summary

### 2.1 What has actually been built

- A public evidence format: per-experiment JSON bundles with a file manifest, a
  Merkle root, a preregistration hash, a signed index and, for some records, an
  OMEGA seal.
- Standalone offline verifiers that recompute statistics from published raw rows
  with no CAIN imports.
- An independent-review package containing a re-analysis, a tamper suite, a
  contamination scan, a Phase 3 factorial gap analysis, a held-out benchmark
  commitment and a reviewer-owned cross-generation instrument.
- A review-time Ed25519 attestation over the KSR-83 and KSR-92 bundles.
- A dual RFC 3161 timestamp anchor (DigiCert + Sectigo) over review-time
  manifests and pinned public keys.
- Public sites (CAIN Studio, MCPGate, ClawX), a Hugging Face mirror and public
  GitHub repositories.
- A prototype fail-closed verifier on a separate remediation branch, built and
  tested during this disclosure.

### 2.2 What has actually been demonstrated

On **constructed, finite substrates**, with **zero model calls**:

- **Invention:** the system admits executable primitives that are outside a
  frozen one-step vocabulary and its two-step closure. In KSR-83 this happened
  in **16/16 seeds**; in KSR-81R, **27** unique primitives were admitted across
  **700** admissions with **0** false positives in the reported run.
- **First-order inheritance:** carrying the learned mechanism improves held-out
  success. KSR-83 H1b: **+0.398** (95% CI +0.316 to +0.481, p=3.2e-08). KSR-92
  H1: reuse versus no sharing, **+0.8465** in the cost metric.
- **Failure-directed diagnosis:** KSR-83 H2a, **+0.435** versus no diagnosis.
- **A strong null on the headline RSI claim:** the equal-compute control is not
  beaten by the required margin. KSR-143R phase 2b: **+0.0433**, below the
  preregistered SESOI of 0.05, p=0.00038; at 1.16× compute the control **ties**
  (−0.0067, p=0.604). Verdict: `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`.
- **Negative transfer and compounding:** KSR-83's late-minus-early slope is
  **−0.225**; far transfer is **−0.047** versus frozen; KSR-92's second-order,
  compounding and cross-domain tests are informative nulls or underpowered.

### 2.3 What was independently checked or freshly reproduced

Precisely:

| Activity | Count | Status |
|---|---|---|
| Paid, scoped, signed **offline artifact** review by Amanda (`1amanda-ctrl`) | 1 | Signature valid; **independence NOT ESTABLISHED** |
| Checks in the 2026-12-07 scoped review | 47 | Signer-reported; 3/3 packaging, 34/34 offline verifiers, 10/12 tamper, 10/10 KSR-84R, 15/16 arms bit-identical |
| Checks in the 2026-12-08 expanded review | 165 across 100 repos | Signer-reported; 91/165 are file-presence checks with **0 manifest hashes** |
| Independent live-engine reproductions | **0** | Engine source withheld; no unaffiliated execution |
| Independent scientific replications | **0** | None |
| Same-team engine replay, seeds 1000–1007 | 16 arms | 15/16 bit-identical; 15 mismatches all in one hash-dependent null control |
| Same-frozen-code 40-seed rerun on an Android/Termux device | 40/40 seeds | **Reviewer-reported; raw logs not held; not independent** |
| External timestamp | 2 TSAs | Review-time only, 2026-12-07; not pre-run |

The 40-seed rerun is the one most often overstated. It reports **14/14 primary
claims, 2/2 structural claims and 15/15 deterministic arms bit-identical**, with
**6 secondary-control deviations** in `SHUFFLED_FAILURE_MEMORY`. But the run
logs are not in the public repository, no signed reviewer report is held, and
nobody has confirmed who ran it or that they are independent. It is therefore
classified **UNVERIFIED**, not "independent reproduction".

### 2.4 What independent researchers can reproduce themselves

- Recompute every KSR-83 and KSR-92 statistic from published raw rows with the
  reviewer's own code.
- Run the vendor offline verifiers and the tamper suites.
- Re-run the KSR-81R engine from the published snapshot on the same seeds.
- Verify the manifests, Merkle roots, Ed25519 signatures and OMEGA seals.
- Verify the dual-TSA RFC 3161 tokens offline against the OS root CA store.
- Rebuild the reviewer-owned cross-generation instrument from its
  preregistration, which is fully specified (modulus 17 affine rules, 10 arms,
  16 seeds, 8 generations).

They **cannot** re-run the withheld KSR-83/KSR-92 engines, and they **cannot**
independently prove that the held-out tasks were never seen in development.

### 2.5 What evidence is still missing

- An unaffiliated, signed, live-engine or reimplementation replication.
- An independent task generator and scorer for every headline claim.
- A pre-run external timestamp of each preregistration (the current anchors are
  review-time only).
- A blinded external novelty judge.
- Independent key custody or a transparency log for the signing authority.
- A fixed record-level verifier that fails closed on a self-consistent forgery.
- The raw logs and signed report for the 40-seed rerun.
- A corrected KSR-81R verification report that matches the current bundle bytes.

---

## 3. Evidence census

### 3.1 Repository and commit facts

| Item | Value |
|---|---|
| Working repository | `/root/cain-studio-platform` |
| Branch | `cain42-2027-products` |
| Local HEAD at audit | `19c08b36156357f66a409dc19f1e1cc9d40d5848` |
| Remote `github` | `https://github.com/cainstudio/Cain-42.git` |
| Remote branch SHA at audit | `23938acdcad3337e0ee0fcd3d4215f20f1890365` |
| Claimed KSR-81R commit `a33ac0a48b125eaa810ad86d9411a6718c3bc6f0` | **DOES NOT EXIST** locally; `git fetch` says "not our ref"; GitHub API returns HTTP 422 "No commit found" |

The claimed KSR-81R commit cannot be verified because it is not present in the
repository or on the remote. This is recorded as a provenance failure, not as a
scientific failure: the published bundle can still be inspected, but the named
commit pin cannot.

### 3.2 KSR-81R — autonomous primitive invention and recursive meta-improvement

**Bundle:** `clawx-site/evidence/ksr81r-autonomous-invention-meta-improvement-2026-12-06/`

| Item | Actual |
|---|---|
| Preregistration hash | `55475a35a52827d3…` (locked in bundle) |
| Seeds | **1000–1039**, 40/40 present, disjoint from pilot seeds 0–5 |
| Arms | **16** |
| Generations | **10** |
| Primary contrasts | **14/14** pass after Holm correction |
| Secondary contrasts | **12** recomputed exactly |
| Structural claims | **2/2** |
| V0 boundary | **0/40** tasks solvable by V0 or Cl₂(V0) |
| Unique primitives | **27**, all standalone-executable, behaviorally non-equivalent |
| Admissions | **700** across 40/40 seeds; **0** false positives in the reported run |
| Full arm solve rate | **0.726** vs frozen **0.530** (+0.196, Holm p=1.10e-14) |
| Inventor-only | **0.863** vs **0.388** (+0.475) |
| Unseen `dynamic` transfer | **0.593** vs **0.297** (+0.295) |
| Offline verifier (this audit) | **15/15 PASS**, 66 manifest entries, Merkle `b1b436f1…` |

**Provenance defect disclosed.** The published `KSR81R_VERIFICATION_REPORT.md`
records **65** manifest entries and Merkle root `dce72f5cd62f04e9…`. The current
bundle has **66** entries and Merkle root `b1b436f131f69e78…`. The current
bundle verifies 15/15, but its own verification report no longer matches the
bytes it describes. This is a reproducibility defect: the frozen artifact
identity changed after the report was written.

**The equal-compute correction.** KSR-81R's claims P7, P8 and P13 compared the
recursive arm against "compute-matched" and "larger-budget" controls that
**reset their library every generation**. Those are no-inheritance controls, not
compute-matched controls. A later internal audit (KSR-143R) ran the missing
control with the library kept:

- at 3× budget, **1.001×** the full arm's operations: **+0.0433** (95% CI
  +0.0208 to +0.0659), p=0.00038, **below the 0.05 SESOI**;
- at 4× budget, **1.162×** the full arm's operations: **−0.0067**, p=0.604;
- a hand-designed meta setting scored **0.767** at **6,560** operations, versus
  **0.726** at **26,715** for the recursive arm.

Verdict: `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`. Reproducing the run does not
change this.

**The six secondary-control deviations.** The 40-seed rerun reports **6**
deviations outside tolerance, all in `SHUFFLED_FAILURE_MEMORY` — a hash-seed
dependent null control. The same 6 appear in the operator's own clean run. They
do not touch any primary contrast, but they mean the claim "15/15 deterministic
arms bit-identical" is false as stated: the correct statement is **15/16 arms
bit-identical** in the 8-seed replay, with **15 field mismatches** confined to
that one control (`non_shuffled_mismatches: 0`).

### 3.3 KSR-83 — certified invention and the measured limits of meta-improvement

**Bundle:** `clawx-site/evidence/ksr83-recursive-intelligence-breakthrough-2026-12-06/`

| Item | Actual |
|---|---|
| Preregistration SHA-256 | `b2ccb0947786b2fb…` |
| Design | 16 fresh seeds × 10 arms × 6 generations, plus far transfer and two near-transfer domains |
| Offline verifier (this audit) | **22/22 PASS** |
| H1a certified out-of-closure primitive | **16/16 seeds** (threshold 90%) → PASS |
| H1b FULL vs NO_INHERITANCE | **+0.398** (95% CI +0.316 to +0.481), Holm p=1.94e-07 → PASS |
| H2a FULL vs NO_DIAGNOSIS | **+0.435** (+0.361 to +0.509), Holm p=1.77e-08 → PASS |
| H2b vs SHUFFLED_FAILURE_MEMORY | **+0.016** (−0.073 to +0.104), p=0.712 → null |
| H5 "not compute" vs 2× | **−0.089** (−0.191 to +0.014), p=0.086 → FAIL |
| H6 far transfer vs frozen | **−0.047** (−0.144 to +0.050), p=0.319 → FAIL |
| H7a compounding late−early | **−0.225** (−0.284 to −0.166), p=6.8e-07 → FAIL (negative) |
| H7b compounding vs reset | **+0.020** (−0.072 to +0.111), p=0.657 → null |
| H8 cost per admitted primitive | **1.143** versus rule ≤0.8 → FAIL |
| Second-order meta | **BLOCKED before the run**: LOSO headroom +0.0069 < 0.10; not a missing experiment |

**Seal history (must not be flattened).** The review-time bundle carries
`OMEGA-000002051` with verdict **DENIED** (`authorizes=false`) because four
presentation files were not in the manifest. A 2026-12-07 packaging fix listed
those files, and the canonical bundle now carries `OMEGA-000002072` with verdict
**ALLOWED**. The scientific record files were unchanged. Both seals are
preserved. The independent-review package deliberately still shows the DENIED
review-time seal, and its attested check returns `PARTIAL`; this is honest, not
a hidden failure.

### 3.4 KSR-92 — shared mechanism discovery

**Bundle:** `clawx-site/evidence/ksr92-shared-mechanism-discovery-2026-12-07/`

| Item | Actual |
|---|---|
| Preregistration | frozen `2026-12-07T05:53:48Z`; hash bound into the record |
| Salt commitment | `sha256(salt_revealed) = c206dc04d77cf9f7…` equals prereg commitment |
| Seeds / generations / arms | **20 × 10 × 13 = 260 lineages** |
| Manifest / Merkle | 15 listed files; Merkle `dfc7ff708cbb7c65…` |
| Offline verifier (this audit) | **15/15 PASS** |
| Seal | `OMEGA-000002065`, **ALLOWED** |
| H1 reuse vs no sharing | **+0.8465** (0.8319–0.8612) → CONFIRMED |
| H4 invariance | **+0.6516** (0.6404–0.6628) → CONFIRMED |
| H7c random shared | **+0.0468** (0.0198–0.0737), Holm 0.0198 → CONFIRMED |
| H2 vs task-specific search | +0.0025, p=0.512 → INFORMATIVE_NULL |
| H3 vs human shared model | −0.0018, p=0.678 → INFORMATIVE_NULL |
| H5 latent mapping | −0.0045, p=0.239 → INFORMATIVE_NULL |
| H8 second-order vs frozen | +0.0091, p=0.071, Holm 0.710 → INFORMATIVE_NULL |
| H9 vs reset | +0.0157, p=0.00054, **below SESOI 0.02** → SIGNIFICANT_BELOW_SESOI |
| H10 compounding vs compute-matched | −0.00035, p=0.922 → INFORMATIVE_NULL |
| H11 within-lineage | +0.0082, p=0.413 → UNDERPOWERED |
| H12 cross-domain | +0.0021, p=0.869 → UNDERPOWERED |
| Reliability | false-ID **1.43%** vs ≤1% gate → **FAIL** |

**Identity check.** KSR-92 resolves KSR-91's "four distinct operators": two are
the same hidden operator in two coordinate systems (G2 orbit), and two are
different random draws. No shared operator exists across tasks. What is shared
is the **class** — low-degree polynomial structure. Under the largest symmetry
group, "identity" is common between unrelated draws, so it is not evidence.

**Zero-model-call claim, exact scope.** The verifier's `zero_model_calls` check
is about **this run only**: $0 API spend and 0 model calls for KSR-92. It is an
algorithmic finite-field experiment. It is **not** evidence that the whole
CAIN-42 programme uses no models, and it is not evidence of AGI or RSI.

### 3.5 Independent-review repository

**Path:** `cain-42-independent-review/`

| Check | Result |
|---|---|
| Full chain verification | **42/42 required checks pass** (reproduced this audit) |
| KSR-83 records | **22/22** |
| KSR-92 records | **15/15** |
| Independent re-analysis | all KSR-83 means/p and all KSR-92 means/p/decisions match within tolerance |
| Phase 3 factorial | **9/10** cells present or approximate; **SINGLE-GENERATION is MISSING** |
| Contamination scan | **7/7** heuristic checks clean; explicitly **not a proof** |
| Held-out commitment | `dfaad836dc028ef6…`, created `2026-12-07T11:06:51Z`, before the hidden file and score |
| Held-out score | **80 tasks, exact accuracy 0.2375** (Wilson 95% 0.158–0.341) |
| Cross-generation instrument | preregistered; H1 inheritance **+0.299**, H2 adaptive **+0.261**; H3 late-vs-early **−0.128**, H4 recursive meta vs inheritance **−0.456** |
| Reviewer verifier tamper suite | **18/18**, **16/16** attacks rejected; Q (pinned TEST-key forgery) accepted by design |
| Dual-TSA RFC 3161 | **11/11**, DigiCert `2026-12-07 11:53:57Z`, Sectigo `11:53:58Z`; **review-time only** |

The contamination scan's limits are part of the result: the task generator is
not independently specified, a clean scan cannot prove the system never saw the
held-out tasks, near-duplicate detection needs the development log, and the
engine source is not inspected.

The held-out benchmark is a **negative** result for generalisation: 23.75%
exact task accuracy on 80 tasks. It is a property of that task set and that
solver, not of any CAIN claim.

### 3.6 Amanda attestation — exact scope

| Item | Actual |
|---|---|
| Reviewer | Amanda (`1amanda-ctrl`) |
| Public key | `yzmWfO1apIrOSmr3wGD/Xr7OGYw/6TtCX0ysUmUu3lQ=` |
| Signature | `NJJQMJ/LwIN+Tq42PaN+lhjuUqFvNArlJtHwiLfYnfb7ozVq+4I9Js7xI3LSn1+dIfTaE6kj2ndUNqvpbxGYAA==` |
| Reviewed | `2026-12-08T03:31:00Z` (earlier scoped review `2026-12-07T18:21:15Z`) |
| 2026-12-07 deterministic offline checks | **47** total: 3/3 packaging, 34/34 standalone bundle verifiers, 10/12 active tamper rejection, 10/10 KSR-84R seal/statistical checks, 15/16 arms bit-identical, seeds 1000–1007 |
| 2026-12-08 expanded scope | 100 repositories, 165 offline verifiers, signer-reported |
| Independence flag | **FALSE** — `reviewer_independence_verified: false` |
| Payment | **$500, paid**, stated by the owner; no receipt or COI declaration published |
| Private-source scripts | **3**, not named, **not verified**, not to be marked PASS |
| Commit pins | **None** in the 2026-12-08 record; exact replay impossible |

The signature is valid over the canonical payload. That proves the holder of
the key signed the scope. It does **not** prove independence, that the checks
were executed, that the checks were non-trivial, or that any AGI/RSI claim is
true. The 2026-12-09 re-audit found that **91 of 165** logged checks were
file-presence checks with **0 manifest hashes**, that the packaging verifier
accepts manifest deletion/truncation, and that a seeded sample of uncovered
repositories contains failures. The attestation is therefore a **paid, scoped,
offline artifact-integrity review**, not an independent live-engine
reproduction.

---

## 4. Hypothesis verdicts

### 4.1 KSR-81R

| # | Hypothesis | Verdict | Basis |
|---|---|---|---|
| 1 | Autonomous primitive invention beyond V0 | **PASS (internal)** | 27 unique primitives; 700 admissions; 0 FP |
| 2 | Genuine primitive novelty | **PASS_INTERNAL_PENDING_EXTERNAL** | outside V0 and Cl₂(V0); no blinded external judge |
| 3 | Failure-directed invention | **PASS (internal)** | P9/P10 diagnosis contrasts |
| 4 | Object-level capability improvement | **PASS (internal)** | 0.726 vs 0.530 |
| 5 | Research efficiency improvement | **PASS in the original report, but qualified** | 493.8 vs 829.7 ops/invention; total compute is higher, so "efficiency" must be stated per invention |
| 6 | Causal knowledge inheritance | **PASS (internal)** | P4/P5 |
| 7 | Meta-improver improvement | **PASS internal, NOT ESTABLISHED at equal compute** | KSR-143R +0.0433 < 0.05 SESOI |
| 8 | Cross-domain transfer | **PASS internal, narrow** | one defined `dynamic` domain, 0.593 vs 0.297 |
| 9 | Generational improvement | **PASS internal** | S10 late vs early |
| 10 | Generational compounding | **PASS internal, NOT ESTABLISHED at equal compute** | same equal-compute correction |
| 11 | Reliability preservation | **PASS_INTERNAL** | 0 false positives reported |
| 12 | Independent scientific validation | **PENDING / NOT ESTABLISHED** | 0 independent |
| 13 | External reproduction | **PENDING / NOT ESTABLISHED** | 0 independent |

**Do not quote "14/14" as "14/14 scientific hypotheses established."** It means
14 preregistered statistical contrasts passed their internal gate. Two of the
14 (P7, P8) and the compounding claim (P13) are invalidated as evidence of
recursion by the equal-compute control.

### 4.2 KSR-83

| Objective | Verdict |
|---|---|
| Autonomous primitive invention | **PASS** |
| New object-level capability | **PASS** |
| Failure-directed invention | **PARTIAL** |
| Research efficiency improvement | **FAIL** |
| Second-order meta-improvement | **FAIL / BLOCKED** |
| Knowledge inheritance | **PASS** |
| Cross-domain transfer | **FAIL** |
| Generational compounding | **FAIL** |
| Anti-plateau effectiveness | **PARTIAL** |
| Reliability | **PASS** |
| Independent novelty validation | **PENDING** |
| Independent reproduction | **PENDING** |

### 4.3 KSR-92

| # | Verdict |
|---|---|
| 01 two-argument structural recovery | **PARTIAL** |
| 02 latent argument map discovery | **FAIL** |
| 03 shared operator identity | **FAIL** |
| 04 transformation-invariant equivalence | **PARTIAL** |
| 05 identifiability from bounded evidence | **PASS** |
| 06 reusable mechanism discovery | **PARTIAL** |
| 07 cross-task transfer | **PARTIAL** |
| 08 cross-domain transfer | **FAIL** |
| 09 causal mechanism inheritance | **FAIL** |
| 10 discovery efficiency improvement | **FAIL** |
| 11 second-order recursive improvement | **FAIL** |
| 12 multigenerational compounding | **FAIL** |
| 13 independent novelty validation | **NOT OBTAINED** |
| 14 independent reproduction | **NOT OBTAINED** |

---

## 5. The security finding

The adversarial suite reports exactly:

```
tests: 7
passed: 6
tamper_detected: 4
self_consistent_forgery_accepted: true
claim_gate_passes: true
```

This was reproduced during this audit on a temporary copy. Details, trust
assumptions and repair are in `ADVERSARIAL_SECURITY_FINDINGS.md`.

Short version: T6 rewrites the raw rows, the published statistics, the manifest
and the Merkle root, and the record-level verifier accepts it **22/22**. T2–T5
show that accidental or partial tampering is caught. T6 shows the structural
limit: a party that controls the whole record can forge a self-consistent
bundle. The "claim gate" still returns `ready_for_independent_review: true`,
because it only checks that no external review is being claimed — it is not a
truth gate. A cryptographic seal proves integrity relative to an anchor, not
truth.

---

## 6. Public evidence classification

The classification scheme is defined in `CLAIMS_AND_LIMITATIONS.md`. The full
machine-readable inventory is `PUBLIC_EVIDENCE_INVENTORY.json`.

| Class | Items |
|---|---|
| **1. VERIFIED ARTIFACT INTEGRITY** | KSR-81R bundle (15/15, but stale verification report); KSR-83 bundle (22/22); KSR-92 bundle (15/15); independent-review chain (42/42); reviewer tamper suite (18/18); dual-TSA (11/11) |
| **2. SUCCESSFUL FRESH REPRODUCTION** | Same-team KSR-84 replay of KSR-81R, 8 seeds × 16 arms × 10 gens; **15/16 arms bit-identical**, 0 non-shuffled mismatches |
| **3. INDEPENDENT OFFLINE REANALYSIS** | **NOT ESTABLISHED.** The reviewer-package reanalysis uses independent code but is operated by the vendor; Amanda's review is signer-reported and independence-unverified |
| **4. INDEPENDENT LIVE-ENGINE REPRODUCTION** | **0** |
| **5. INDEPENDENT SCIENTIFIC REPLICATION** | **0** |
| **6. SUPPORTED PRELIMINARY FINDING** | KSR-83 H1a/H1b/H2a; KSR-92 H1/H4/H7c; KSR-81R invention and inheritance on constructed substrates; KSR-92 zero-model-call scope |
| **7. NOT ESTABLISHED** | AGI; Level E; general RSI; second-order meta-improvement; generational compounding; cross-domain transfer; universal security; independent validation |
| **8. FAILED** | KSR-83 H5/H6/H7a/H7b/H8; KSR-92 H2/H3/H5/H8/H10/H11/H12 and reliability; KSR-81R P7/P8/P13 as recursion evidence; KSR-143R equal-compute second-order |
| **9. BLOCKED** | KSR-83 H3/H4 (preregistered blocked); official external benchmarks; external live-engine execution (source withheld); Android tamper suite (`os.link` unavailable) |
| **10. UNVERIFIED** | 40-seed Termux rerun (logs not held); Amanda's execution environment; 3 private-source scripts; 783 uncovered repositories; claimed KSR-81R commit `a33ac0a…`; stale KSR-81R verification report |

---

## 7. What the security weaknesses reveal

1. **Integrity is not truth.** A self-consistent forgery passes a record-level
   verifier. Seals and manifests prove that bytes have not changed relative to
   an anchor; they do not prove the bytes describe a real experiment.
2. **A pin inside the artifact is not a trust anchor.** The attested verifier
   requires a pinned key, but the pin file travels with the evidence. Test Q
   shows that a forgery signed by a pinned test key passes. The missing piece is
   an **external** trust root and an **independent** signature.
3. **Presence checks inflate counts.** More than half of the 165 signed checks
   are "3 required files, 0 manifest hashes". A headline count of 165 PASSES is
   technically true and materially misleading unless the composition is shown.
4. **The claim gate is not a scientific gate.** It checks whether external
   review is falsely claimed; it does not check whether the statistics are true.
5. **Metadata can launder a claim.** A forged `INDEX.json`, `MANIFEST.sha256`
   and `MERKLE_ROOT.txt` are enough to turn an arbitrary raw row into a
   "verified" record if the verifier trusts the bundle's own metadata.
6. **Historical evidence is not retroactively broken, but it is not
   self-authenticating.** The recorded hashes and seals still describe the
   historical bytes. What is missing is an independent anchor proving who
   produced them and when, before the run.

---

## 8. What independent researchers can reproduce

Step-by-step instructions are in `PUBLIC_VERIFICATION_GUIDE.md` and
`EXTERNAL_REPLICATION_REQUIREMENTS.md`.

In short:

```bash
# 1. Record-level verification (offline, stdlib only)
python3 -I verify_ksr83_offline.py .
python3 -I verify_ksr92_offline.py .
python3 -I verify_ksr81r_offline.py

# 2. Reviewer reanalysis and tamper suite
python3 analysis/reanalyse_ksr.py
python3 adversarial/tamper_suite.py

# 3. Chain and timestamps
python3 verification/verify_chain.py
python3 anchors/verify_rfc3161.py

# 4. Fail-closed remediation tests
CAIN_IR=/path/to/cain-42-independent-review ./remediation/run_tests.sh
```

A researcher who wants to count as **independent** must satisfy the conditions
in `EXTERNAL_REPLICATION_REQUIREMENTS.md`: no employment, equity, contract,
advisory, co-authorship, payment or close personal relationship; a signed COI
declaration; exact commit pins; raw logs with SHA-256; a signed report under
their own key; and publication of what they did **not** verify.

---

## 9. What evidence is still missing

| Missing evidence | Consequence |
|---|---|
| Unaffiliated live-engine or reimplementation replication | Cannot claim independent scientific replication |
| Independent task generator and scorer | Held-out status is asserted, not provable |
| Pre-run external timestamp | Cannot prove preregistration preceded the run |
| Blinded external novelty judge | Novelty is exact but internal |
| Independent key custody / transparency log | Cannot prove who signed |
| Fail-closed verifier deployed on the main evidence path | Forgeries still pass the record-level verifier |
| Raw logs and signed report for the 40-seed rerun | The rerun stays UNVERIFIED |
| Corrected KSR-81R verification report | Artifact identity is inconsistent |
| Full coverage of the 783 uncovered repositories | The 100-repo scope is not the population |
| Resolution of the claimed KSR-81R commit | The named commit pin cannot be checked |

---

## 10. Bottom line

CAIN-42 is a real experimental programme with real artifacts, real verifiers,
real negative results and a real willingness to publish failures. It is **not**
an established AGI, not established RSI, and not Level E. Its strongest
defensible claim is **bounded, constructed-substrate first-order improvement**.
Its headline recursive claim fails the equal-compute control by its own
preregistered threshold. Its evidence chain is cryptographically intact but not
independently anchored, and its record-level verifier accepts a self-consistent
forgery.

The correct public sentence is:

> **CAIN-42 has limited, constructed-substrate evidence of first-order
> inheritance and bounded invention. It has not demonstrated second-order
> recursive self-improvement, AGI, Level E, or independent replication. Its
> records are internally consistent and partially reproducible, but not
> independently validated.**

Evidence before claims. Reproduction before recognition. Independent scrutiny
before scientific acceptance.

---

## Appendix A — Exact verification commands and outputs

| Command | Result |
|---|---|
| `python3 -I verify_ksr81r_offline.py` | `SUMMARY: 15/15 checks passed -> VERIFIED` |
| `python3 -I verify_ksr83_offline.py .` | `22/22 checks passed` |
| `python3 -I verify_ksr92_offline.py .` | `15/15 checks passed` |
| `python3 verification/verify_chain.py` | `{"all_required_checks_pass": true, "n_checks": 42}` |
| `python3 verifier/tamper_suite.py` | `18/18 passed, 16/16 attacks rejected` |
| `python3 adversarial/tamper_suite.py` | `tests 7, passed 6, tamper_detected 4, self_consistent_forgery_accepted true, claim_gate_passes true` |
| `python3 anchors/verify_rfc3161.py` | 11/11, DigiCert + Sectigo `Verification: OK` |
| `python3 analysis/reanalyse_ksr.py` | all means/p/decisions match |
| `CAIN_IR=… ./remediation/run_tests.sh` | `RESULT: 8 passed, 0 failed` |

## Appendix B — Seal and signature facts

| Record | Seal | Verdict | Authorizes | Note |
|---|---|---|---|---|
| KSR-83 (review-time bundle) | `OMEGA-000002051` | **DENIED** | false | preserved; packaging defect |
| KSR-83 (canonical bundle) | `OMEGA-000002072` | **ALLOWED** | true | packaging fix; scientific files unchanged |
| KSR-92 | `OMEGA-000002065` | **ALLOWED** | true | 15/15 verifier |

A seal is an integrity record, not a truth judgment. A DENIED seal is not an
approval. An ALLOWED seal is not independent review.

## Appendix C — Definitions

- **Record-level verification:** recompute published statistics from published
  rows and check hashes. Does not execute the engine.
- **Partial reproduction:** re-run part of the analysis or a reference scorer.
- **Independent replication:** an unaffiliated party runs the experiment with an
  independent generator, scorer and analysis, under a protocol fixed in advance.
- **AGI:** a general-intelligence bar; not met by any result here.
- **RSI:** recursive self-improvement; only first-order, constructed-substrate
  evidence is supported. Second-order is not established.
- **Level E:** an internal capability tier; not established.
