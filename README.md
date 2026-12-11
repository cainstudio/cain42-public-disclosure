# CAIN-42 Public Scientific Disclosure — 2026-12-11

**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`

This package is the complete public account of the CAIN-42 research programme as
inspected on 2026-12-11. It is a scientific transparency record, not marketing.

## Read first

| File | What it is |
|---|---|
| [`PUBLIC_SCIENTIFIC_DISCLOSURE.md`](PUBLIC_SCIENTIFIC_DISCLOSURE.md) | The main report: what CAIN-42 is, what was built, demonstrated, reproduced and missed |
| [`CLAIMS_AND_LIMITATIONS.md`](CLAIMS_AND_LIMITATIONS.md) | Every claim, its classification, evidence, source and limitation |
| [`ADVERSARIAL_SECURITY_FINDINGS.md`](ADVERSARIAL_SECURITY_FINDINGS.md) | The accepted self-consistent forgery, trust assumptions and repair |
| [`EXPERIMENTAL_FAILURES_AND_NULL_RESULTS.md`](EXPERIMENTAL_FAILURES_AND_NULL_RESULTS.md) | Every negative, null, blocked and partial result |
| [`EXTERNAL_REPLICATION_REQUIREMENTS.md`](EXTERNAL_REPLICATION_REQUIREMENTS.md) | What counts as independent replication and who qualifies |
| [`PUBLIC_VERIFICATION_GUIDE.md`](PUBLIC_VERIFICATION_GUIDE.md) | Commands an outside party can run |
| [`FINAL_AUDIT_SUMMARY.md`](FINAL_AUDIT_SUMMARY.md) | Commits, counts, verdicts, publication status, blockers, next experiments |

## Machine-readable

| File | What it is |
|---|---|
| [`PUBLIC_EVIDENCE_INVENTORY.json`](PUBLIC_EVIDENCE_INVENTORY.json) | Artifact inventory with classification |
| [`REPRODUCTION_AND_REVIEW_REGISTER.json`](REPRODUCTION_AND_REVIEW_REGISTER.json) | Every reproduction and review attempt |
| [`FINAL_AUDIT_SUMMARY.json`](FINAL_AUDIT_SUMMARY.json) | Final audit summary |
| [`PUBLICATION_LOG.json`](PUBLICATION_LOG.json) | What was actually published, with results |
| [`SHA256SUMS.txt`](SHA256SUMS.txt) | Integrity of this package |

## Remediation

[`remediation/`](remediation/) contains the fail-closed verifier prototype and
its 8/8 regression suite. It is a separate branch
(`cain42-fail-closed-remediation`, commit `7927665bb…`), not a deployed repair.

## Headline findings

- KSR-81R, KSR-83 and KSR-92 offline verifiers pass **15/15, 22/22 and 15/15**.
- The independent-review chain passes **42/42**.
- KSR-81R's equal-compute control is **+0.0433**, below its **0.05** SESOI:
  `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`.
- KSR-83's compounding slope is **−0.225**; transfer and cost claims fail.
- KSR-92's second-order, compounding and cross-domain tests are null or
  underpowered; reliability fails.
- The record-level tamper suite is **6/7**; a fully self-consistent forgery is
  **accepted**; the claim gate still passes.
- One paid, scoped attestation exists; independence is **NOT ESTABLISHED**.
- Independent replications: **0**. Live-engine reproductions: **0**.

## Integrity

```bash
sha256sum -c SHA256SUMS.txt
```

## Licence and provenance

The disclosure text is released for public inspection. The cited evidence
bundles retain their original provenance and licences. No sealed historical
record was modified.

> Evidence before claims. Reproduction before recognition. Independent scrutiny
> before scientific acceptance.
