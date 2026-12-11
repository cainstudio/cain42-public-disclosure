# CAIN-42 — External Replication Requirements

**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Disclosure date:** 2026-12-11

This file defines what counts as independent replication, what a reviewer must
publish, and what will **not** be counted. It is deliberately strict. The point
is to make "independent" mean something.

---

## 1. The four levels (never merge them)

| Level | Definition | Current count |
|---|---|---|
| **L1 — Internal verification** | The originating team re-runs its own verifiers on its own records. | Done (many) |
| **L2 — Independent offline reanalysis** | An unaffiliated party recomputes statistics from published raw rows with their own code. | **0** |
| **L3 — Independent reimplementation** | An unaffiliated party rebuilds the mechanism from the paper/specification without the vendor's engine, and runs it. | **0** |
| **L4 — External reproduction** | L3 on fresh seeds and fresh tasks, preregistered, with a signed report and raw logs. | **0** |

A paid review stays a paid review. A valid signature does not raise a
submission's level. A record-level PASS is L1.

---

## 2. Who counts as independent

An eligible reviewer must have **none** of the following:

- employment, equity, contracting, consulting or advisory relationship with
  CAIN-42, FIRME AI CORPORATION, or any author;
- co-authorship or collaboration with any author in the last 36 months;
- payment or compensation from the vendor for this review;
- a family or close personal relationship with any author;
- control of, or write access to, the vendor's evidence repositories.

The reviewer must:

1. publish a signed **conflict-of-interest declaration**;
2. publish their **public key** through a channel they control (institutional
   page, DNS, Keybase, GitHub account with a verifiable history, or equivalent);
3. publish the **exact commit SHAs** of the code and evidence they reviewed;
4. publish the **exact environment**: OS, architecture, Python version, package
   versions, CPU, and any relevant container digest;
5. keep and publish the **raw logs**, with a SHA-256 for each log;
6. sign the report with **their own key**;
7. state explicitly what they did **not** verify.

A reviewer who is paid, employed, contracted or personally connected is
**affiliated**, regardless of the signature. A reviewer whose only public key is
inside the artifact under review is not externally anchored.

---

## 3. What a replication must include

### 3.1 Frozen source and dependencies

- Engine source or a complete reimplementation specification.
- Exact commit SHA of every file used.
- Exact dependency versions (lockfile), not "latest".
- A container image digest or a reproducible build recipe where possible.

### 3.2 Preregistered hypotheses

- The hypothesis, null, alternative, SESOI, test, correction and stopping rule,
  frozen **before** execution.
- A public timestamp or hash commitment of the preregistration **before** the
  run. A timestamp published after the run does not prove ordering.

### 3.3 Experiment instructions

- One-command run, or a numbered procedure with expected wall time.
- Seeds and task families fixed in advance.
- Budget matching rule stated and enforced.
- All controls, including the **equal-compute with inherited library** control.
- No optional stopping, no arm added after seeing results.

### 3.4 Raw data

- Every per-seed, per-generation, per-arm row.
- The exact schema and units.
- A manifest and Merkle root over the raw files.
- The scorer's code and known-answer tests.

### 3.5 Independent analysis

- The reviewer's own statistical code, not the vendor's.
- Paired tests, CIs, effect sizes, SESOI decisions and Holm correction.
- A statement of any methodological disagreement and its effect.
- A bootstrap/permutation check where the preregistered method is parametric.

### 3.6 Expected outputs

The package must state, before the run, what counts as:

- **REPRODUCED:** the preregistered decision matches within tolerance;
- **PARTIAL:** some contrasts match, others do not;
- **FAILED:** the decision does not match or the effect reverses;
- **BLOCKED:** the run could not be completed, with the reason.

A FAIL is as publishable as a PASS.

### 3.7 Integrity verification

- Manifest hashes, Merkle root, signature and seal checks.
- The reviewer's own copy of the expected hashes, obtained **before** the run.
- A statement that the bundle was not modified during the run.

### 3.8 Known limitations

- Constructed versus open-world substrate.
- Withheld components.
- Confounds (compute, host load, task family, seed reuse).
- What the result does **not** show.

### 3.9 Reproducibility checklist

Use this checklist and publish the completed version:

- [ ] Commit SHAs pinned for code and evidence.
- [ ] Environment recorded exactly.
- [ ] Dependency lockfile published.
- [ ] Preregistration hash/timestamp published before the run.
- [ ] Seeds and tasks fixed before the run.
- [ ] All arms and controls run, including the equal-compute control.
- [ ] Budget matching verified, not asserted.
- [ ] Raw rows published with schema.
- [ ] Manifest and Merkle root recomputed.
- [ ] Signature and seal verified with an external trust root.
- [ ] Statistics recomputed with independent code.
- [ ] Negative and null results included.
- [ ] COI declaration signed.
- [ ] Report signed with the reviewer's own key.
- [ ] "What was not verified" stated.
- [ ] Raw logs published with per-log SHA-256.

### 3.10 Reporting discrepancies

Open a public issue in the evidence repository and include:

- the exact claim ID and source line;
- the command run and its full output;
- the expected and observed values;
- the environment;
- whether the discrepancy changes a decision or only a number;
- a minimal reproduction, if possible.

Do not contact authors privately to resolve a scientific discrepancy. Public
disagreement is part of the record. A correction must be published as a new
record; the old record is not silently overwritten.

---

## 4. What will not be counted

| Submission | Why it is not independent replication |
|---|---|
| A re-run by the vendor on another device | Same team, same source |
| A re-run of a frozen log | Not an execution |
| A signature over a vendor-supplied log | Signature ≠ execution |
| 165 file-presence checks | Most check that files exist |
| A record-level PASS | Integrity relative to a self-supplied root |
| A paid review | Affiliated by payment |
| A review with no commit pins | Cannot be replayed exactly |
| A report that only confirms | No negative controls attempted |
| A claim of "AGI" from a benchmark gain | Does not meet the AGI bar |

---

## 5. Minimum viable independent study

Start with the strongest, most falsifiable claim:

**C-03 (KSR-83 H1b):** carrying a certified out-of-closure primitive improves
held-out success versus no inheritance.

Protocol:

1. Write an independent generator for finite algebras and hidden operators.
   Do not import CAIN code.
2. Write an independent scorer. Include known-answer tests.
3. Freeze the generator, scorer, seeds and analysis. Publish a hash/timestamp.
4. Arms: `INHERITANCE`, `NO_INHERITANCE`, `RESET`, `RANDOM`, `COMPUTE_MATCHED`.
5. Match total candidate evaluations, not just wall time.
6. Run at least 16 seeds. Report every seed.
7. Compute paired effects, CIs, SESOI decisions and Holm correction with your
   own code.
8. Publish raw rows, logs, environment, COI and signed report.
9. State what you did not verify.

A second study should test **KSR-92 H1** (reuse vs no sharing) and the missing
**SINGLE-GENERATION** cell from the Phase 3 factorial.

A third study should test the **equal-compute** KSR-81R control with the library
kept, on fresh seeds, to confirm or refute `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`.

---

## 6. Acceptance criteria for the public register

A submission is counted as an **independent replication** only when all of the
following are published together:

- signed COI declaration;
- exact commit pins and environment;
- full raw logs with SHA-256 per log;
- raw data and analysis code;
- a signed attestation under the reviewer's own key, published outside the
  vendor's repositories;
- a public statement of what was **not** verified;
- a decision per preregistered hypothesis, including FAIL and BLOCKED.

Until then the register line stays:

> `Independent replications: 0 · Live engine reproductions: 0 · Independence: NOT ESTABLISHED`

---

## 7. Current package status

| Component | Available? | Where |
|---|---|---|
| KSR-83 bundle + raw rows + verifier | Yes | `clawx-site/evidence/ksr83-…/`; `cain-42-independent-review/evidence/ksr83/` |
| KSR-92 bundle + raw rows + verifier | Yes | `clawx-site/evidence/ksr92-…/`; `cain-42-independent-review/evidence/ksr92/` |
| KSR-81R bundle + published engine snapshot | Yes | `clawx-site/evidence/ksr81r-…/` |
| KSR-81R rerun raw logs | **No** | only a terminal log supplied by the vendor |
| KSR-83/KSR-92 engine source | **No** | withheld by IP policy |
| Held-out task generator | **No** | internal; commitment only |
| Reviewer-owned cross-generation instrument | Yes | `cain-42-independent-review/benchmarks/crossgen/` |
| Dual-TSA tokens | Yes | `cain-42-independent-review/anchors/rfc3161/` |
| Fail-closed verifier prototype | Yes | branch `cain42-fail-closed-remediation` |
| Amanda signed attestation | Yes | `EXTERNAL_REVIEW_STATUS.md`; ledger |
| Amanda raw run logs | **No** | not published |
| COI declaration / payment receipt | **No** | not published |

---

## 8. Contact and disclosure rules

- Use the public issue tracker of the relevant repository.
- Publish your report, positive or negative, under your own control.
- Do not request or accept payment for an "independent" review.
- Do not allow the vendor to edit your report. A vendor response may be
  published beside it.
- If you find a security issue, publish a minimal reproduction and a proposed
  fix; do not exploit it against live systems.

---

## 9. Honest conclusion

The package is **ready for independent review**. It is **not** independently
reviewed, and it is **not** independently replicated. A reviewer who follows
this document can produce the first genuine independent result. That result may
confirm, qualify or refute the current claims. All three outcomes are useful.
