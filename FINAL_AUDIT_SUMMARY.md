# CAIN-42 — Final Audit Summary

**Disclosure date:** 2026-12-11
**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Audit commit:** `19c08b36156357f66a409dc19f1e1cc9d40d5848`
**Branch:** `cain42-2027-products`
**Remote:** `https://github.com/cainstudio/Cain-42.git` (`23938acdcad3337e0ee0fcd3d4215f20f1890365` at audit)

Machine-readable companion: `FINAL_AUDIT_SUMMARY.json`.

---

## 1. One-paragraph result

CAIN-42 has real, offline-verifiable records and a genuine experimental
programme. On constructed substrates it shows **first-order inheritance and
bounded invention**. It does **not** show second-order recursive
self-improvement at equal compute, generational compounding, cross-domain
transfer, AGI, Level E, or independent replication. Its record-level verifier
accepts a fully self-consistent forgery, and its one external review is paid and
scoped with independence unverified. The correct public claim is bounded and
preliminary.

---

## 2. Exact commits

| Item | SHA |
|---|---|
| Audit HEAD (local) | `19c08b36156357f66a409dc19f1e1cc9d40d5848` |
| Remote branch `cain42-2027-products` | `23938acdcad3337e0ee0fcd3d4215f20f1890365` |
| Remediation branch `cain42-fail-closed-remediation` | `7927665bb537dfaaff333eea7fe3ef6a0305ffef` |
| Claimed KSR-81R commit `a33ac0a…` | **NOT FOUND** (local, remote, GitHub API 422) |

---

## 3. Exact verification counts

| Check | Result |
|---|---|
| KSR-81R offline verifier | **15/15**; 66 manifest entries; Merkle `b1b436f1…` |
| KSR-81R report vs bundle | report says 65 / `dce72f5c…` → **stale** |
| KSR-83 offline verifier | **22/22** |
| KSR-92 offline verifier | **15/15** |
| Independent-review chain | **42/42** |
| Reviewer tamper suite | **18/18**, **16/16** attacks rejected |
| Record-level tamper suite | **7** tests, **6** passed, **4** tamper detected, **T6 accepted** |
| Dual RFC 3161 | **11/11**, DigiCert 11:53:57Z, Sectigo 11:53:58Z, review-time only |
| Phase 3 factorial | **9/10** cells; `SINGLE-GENERATION` missing |
| Contamination scan | **7/7** heuristic only |
| Held-out benchmark | **80** tasks, exact accuracy **0.2375** (Wilson 0.158–0.341) |
| Fail-closed remediation | **8/8** tests, forgery refused |

---

## 4. Exact reproduction results

| Attempt | Result | Independent? |
|---|---|---|
| KSR-81R internal 40-seed confirmatory (1000–1039) | 14/14 primary, 2/2 structural, 16 arms, 10 gens | No |
| KSR-84 engine replay (1000–1007) | 15/16 arms bit-identical; 0 non-shuffled mismatches; 15 mismatches in `SHUFFLED_FAILURE_MEMORY` | No (same team) |
| 40-seed Termux rerun | 40/40, 14/14, 2/2, 15/15 deterministic arms, **6 secondary-control deviations** | **No; UNVERIFIED** (logs not held) |
| KSR-143R equal-compute control (3000–3039) | **+0.0433** at 1.001× compute (<0.05 SESOI); **−0.0067** at 1.162× | No |
| Independent offline reanalysis | **0** | — |
| Independent live-engine reproduction | **0** | — |
| Independent scientific replication | **0** | — |

**KSR-143R verdict:** `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`.

---

## 5. Exact hypothesis verdicts

### KSR-81R

`invention PASS_INTERNAL · novelty PASS_INTERNAL_PENDING_EXTERNAL ·
failure-directed PASS_INTERNAL · object capability PASS_INTERNAL · research
efficiency QUALIFIED_PER_INVENTION · inheritance PASS_INTERNAL · meta-improver
NOT_ESTABLISHED_AT_EQUAL_COMPUTE · cross-domain PASS_INTERNAL_NARROW ·
generational improvement PASS_INTERNAL · compounding
NOT_ESTABLISHED_AT_EQUAL_COMPUTE · reliability PASS_INTERNAL · independent
validation NOT_ESTABLISHED · external reproduction NOT_ESTABLISHED`

### KSR-83

`invention PASS · object capability PASS · failure-directed PARTIAL · research
efficiency FAIL · second-order FAIL_BLOCKED · inheritance PASS · cross-domain
transfer FAIL · compounding FAIL · anti-plateau PARTIAL · reliability PASS ·
independent novelty PENDING · independent reproduction PENDING`

Key numbers: H1b **+0.398**; H2a **+0.435**; H2b +0.016 null; H5 **−0.089**;
H6 **−0.047**; H7a **−0.225**; H8 cost ratio **1.143** FAIL.

### KSR-92

`structural recovery PARTIAL · latent mapping FAIL · shared operator identity
FAIL · invariant equivalence PARTIAL · identifiability PASS · reusable mechanism
PARTIAL · cross-task transfer PARTIAL · cross-domain transfer FAIL · causal
inheritance FAIL · discovery efficiency FAIL · second-order FAIL · compounding
FAIL · independent novelty NOT_OBTAINED · independent reproduction NOT_OBTAINED`

Key numbers: H1 **+0.8465**, H4 **+0.6516**, H7c **+0.0468** confirmed; H8
+0.0091 (Holm 0.710) null; reliability **1.43%** vs ≤1% FAIL.

### Programme

`AGI NOT_ESTABLISHED · RSI EXPERIMENTAL · LEVEL_E NOT_ESTABLISHED ·
universal security NOT_ESTABLISHED`

---

## 6. Exact adversarial security findings

```
tests: 7
passed: 6
tamper_detected: 4
self_consistent_forgery_accepted: true
claim_gate_passes: true
```

- Accepted forgery: **T6**, a fully self-consistent rebuild of raw rows,
  statistics, manifest and Merkle root; the verifier returns **22/22**.
- Signing-authority provenance checked: **No** in the sense that matters. The
  pin travels with the artifact; no external binding.
- Attacker can replace evidence and recompute consistent hashes: **Yes**, at the
  record level. Not without the private key at the attested level.
- Claim gate relies on attacker-controlled metadata: **Yes**. It checks claims,
  not truth.
- Missing anchors: external key publication, independent countersignature,
  pre-run TSA, transparency log, independent generator/scorer, TEE,
  COI/payment records, exact commit pins.
- Historical bytes: **not modified**; no historical forgery demonstrated; the
  verifier cannot rule one out.
- Repair: separate branch `cain42-fail-closed-remediation`, commit
  `7927665bb…`, 8/8 tests pass; **not deployed**.

---

## 7. External review and replication counts

| Count | Value |
|---|---:|
| Signed external attestations | **1** |
| Reviewer independence verified | **0** |
| Paid reviews | **1** ($500) |
| Checks in 2026-12-07 scoped review | **47** (signer-reported) |
| Repositories in 2026-12-08 scope | **100** (signer-reported) |
| Offline verifiers in 2026-12-08 scope | **165** (signer-reported) |
| Of which presence-only | **91** |
| Private scripts unverified | **3** |
| Independent offline reanalyses | **0** |
| Independent live-engine reproductions | **0** |
| Independent scientific replications | **0** |
| Institutional certifications | **0** |

The 40-seed rerun is **not** counted as independent. It is same-frozen-code,
vendor-logged and unverified.

---

## 8. Publication status

| Surface | Status | Verification |
|---|---|---|
| Local package | **SUCCESS** | `CAIN42_PUBLIC_DISCLOSURE_2026-12-11/` |
| CAIN Studio | **SUCCESS (live)** | `https://cainstudio.online/public-disclosure-2026-12-11.html` → HTTP 200, status line present; homepage banner not observed |
| MCPGate | **SUCCESS (live)** | `https://mcpgate.online/public-disclosure-2026-12-11.html` → HTTP 200, status line present; homepage banner not observed |
| ClawX | **SUCCESS (live)** | `https://clawx.click/public-disclosure-2026-12-11.html` → HTTP 200, status line present; homepage banner not observed |
| Hugging Face Space | **SUCCESS** | `vicentenoriega/CAIN-42` under `public-disclosure/`; initial commit `6b9e4109…` |
| Public GitHub | **SUCCESS** | `https://github.com/cainstudio/cain42-public-disclosure`; initial commit `7d191cdd…` |
| Public Observatory | **SUCCESS (live)** | `https://clawx.click/rsi-observatory.html` → HTTP 200, banner present |
| Public Cockpit | **SUCCESS (live)** | `https://clawx.click/rsi-cockpit.html` → HTTP 200, banner present |
| RSI evidence squares | **SUCCESS (local)** | `public_disclosure_2026_12_11` pointer added, history preserved |
| `CAIN42_PUBLICATION_STATE.json` | **SUCCESS (local)** | overclaims corrected, previous values preserved |

A publication is listed as successful only where the operation returned success.
Local page writes are not the same as a live deployment check; live HTTP results
are recorded in `PUBLICATION_LOG.json`.

---

## 9. Outstanding blockers

1. No unaffiliated live-engine or reimplementation replication.
2. KSR-83 and KSR-92 engine source withheld.
3. Paid review independence not established; 91/165 checks presence-only; 3
   private scripts unverified.
4. Record-level verifier accepts a self-consistent forgery; fail-closed prototype
   not deployed.
5. No pre-run external timestamp of preregistrations.
6. Held-out task generator not independently specified.
7. Claimed KSR-81R commit `a33ac0a…` does not exist.
8. KSR-81R verification report does not match the current 66-entry bundle.
9. 40-seed Termux rerun raw logs and signed report not held.
10. `SINGLE-GENERATION` factorial cell missing.
11. KSR-92 reliability gate failed (1.43% vs ≤1%).
12. `reviewer_kit_rsi4` cannot run as shipped (missing `MANIFEST.json`/bundles).

---

## 10. Recommended next experiments

1. Independent reimplementation of KSR-83 H1b on fresh finite algebras, with a
   fresh generator and scorer, preregistered and externally timestamped before
   the run.
2. Equal-compute KSR-81R control with the library kept, on seeds independent of
   `0–5`, `1000–1039`, `2000–2039`, `3000–3039` and `9999`.
3. The missing `SINGLE-GENERATION` factorial cell at matched total compute.
4. KSR-92 H1/H4 replication with an independent task generator and a blinded
   scorer.
5. Deploy the fail-closed verifier on the main evidence path and re-verify every
   published bundle.
6. Publish the 40-seed rerun raw logs and a signed reviewer report, or withdraw
   the reproduction claim.
7. Replace the KSR-81R verification report with one matching the current
   bundle, or restore the 65-entry bundle.
8. Establish an external public-key root and an independent
   countersignature/quorum for scientific-claim bundles.
9. Run a blinded external novelty judge for KSR-83 primitives.
10. Re-run a powered held-out benchmark; the current 23.75% exact accuracy is
    weak and must not be generalised.

---

## 11. Final public sentence

> **CAIN-42 has limited, constructed-substrate evidence of first-order
> inheritance and bounded invention. It has not demonstrated second-order
> recursive self-improvement, AGI, Level E, or independent replication. Its
> records are internally consistent and partially reproducible, but not
> independently validated.**

Evidence before claims. Reproduction before recognition. Independent scrutiny
before scientific acceptance.
---

## 12. Audit artifacts and publication commits

| Item | Value |
|---|---|
| Main repository local disclosure commit | `b57386324fdc53c9ba4dd97b93dd19f743ac7aee` |
| Public package initial commit | `7d191cdd03c3fc06e1e486a60826bed43528bc85` |
| Public package latest observed snapshot | `c613c9a` |
| Hugging Face initial commit | `6b9e410988f463071476cc07e56813209855e73f` |
| Hugging Face latest observed snapshot | `850ecdda95b190e1ad8fca4bb573f2df0426a19f` |
| Publication-state correction patch | `patches/CAIN42_PUBLICATION_STATE.correction.json` |

The main repository's shared working tree already contained unrelated staged
work. The disclosure was committed with `git commit --only` over the disclosure
paths, so no other session's changes were included. The public package and the
Hugging Face mirror are self-contained.

The `CAIN42_PUBLICATION_STATE.json` correction is published as a patch file
rather than folded into an unrelated working-tree commit. It changes only the
public interpretation; no historical experiment record or seal is modified.

