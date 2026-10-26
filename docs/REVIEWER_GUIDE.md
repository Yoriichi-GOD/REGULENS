# Review REGULENS in five minutes

[Back to the repository](../README.md) · [SIH submission deck](../Research/2026-10-26_REGULENS_SIH_Submission/deliverables/REGULENS_SIH26261_Team_SN.pptx) · [Run locally](LOCAL_DEVELOPMENT.md)

REGULENS is a local preliminary-scrutiny workbench: submitted documents become inspectable findings, an officer records the interpretation, and the evidence/history remain attached. The demo institutions, issuer responses and regulatory predicates are fictional/simulation data.

## A short evidence trail

| Time | Inspect | What it demonstrates |
| :--- | :--- | :--- |
| 0:00–0:45 | [Dashboard](sih_presentation_assets/screenshots/01_dashboard.png) | A working review interface, application states and local evidence store |
| 0:45–2:00 | [APP-DEMO-018 summary](sih_presentation_assets/screenshots/03_case_summary.png), then [missing checklist](sih_presentation_assets/screenshots/04_missing_document_checklist.png) | Explicit case priority and readable absence of required evidence |
| 2:00–3:00 | [Selected expiry source](sih_presentation_assets/screenshots/05_evidence_linked_expiry.png), then [officer action](sih_presentation_assets/screenshots/06_plain_language_review.png) | A finding stays associated with the highlighted original field and the next human action |
| 3:00–4:00 | [Complete case](sih_presentation_assets/screenshots/02_complete_case.png) and [unavailable source](sih_presentation_assets/screenshots/07_source_unavailable.png) | Completeness, missing evidence and uncertain source status remain distinct |
| 4:00–5:00 | [Current scorecard](SIH26261_BENCHMARK_SCORECARD.md) and [limitations](../README.md#verification-and-limits) | Same-file measurements, original-parser comparison and evidence boundaries |

These timings allocate reading time; they are not measured task-completion results. Screenshots are actual Chromium captures from a synthetic evidence run. Their counts describe that captured store, not the 96-package benchmark population. No hosted demo is available.

## Three cases after local setup

### APP-DEMO-018 — Missing evidence and conflicting values

Open **Applications → APP-DEMO-018**. Read the case summary. Open the document checklist to see what is required, submitted or substituted by a mock record. Select the expired NOC finding: the original date and selected finding should remain visibly associated. Inspect the intake mismatch and correction-pending uncertainty. Review and rectification are separate officer actions.

Expected seeded status: `INCOMPLETE`. Missing affidavit, expired NOC, intake mismatch and a revision/correction lead are demonstration conditions. A revision lead is not proof of forgery.

### APP-DEMO-001 — Preliminary completeness

Inspect **APP-DEMO-001** and its current run. Expected seeded status: `PRELIMINARY_COMPLETE`. This means the modeled preliminary checks passed; it is not institutional approval or a legal determination.

### APP-DEMO-027 — Unavailable source

Inspect **APP-DEMO-027** and source verification. Expected seeded status: `REQUIRES_REVIEW`. Unavailable mock issuer responses must remain unresolved and must not become confirmed matches.

Review/request actions save to the selected local store. For a read-only walkthrough, inspect findings and exports without saving a review or requesting rectification.

[All case facts and source references](sih_presentation_assets/DEMONSTRATION_CASES.md) · [Rendered actual report, page 1](sih_presentation_assets/screenshots/09_preliminary_report_page-1.png) · [Page 2](sih_presentation_assets/screenshots/09_preliminary_report_page-2.png)

## What the numbers support

The V2 test has 96 packages / 384 document records. REGULENS correctly assigns 95/96 preliminary statuses; the earlier parser assigns 75/96. Critical-field exact extraction is 98.90% across 1,916 expected values; all-field exact extraction is 81.59% across 2,684 values. The same pretrained OCR weights are used.

All 52 procedurally expected review cases are routed to review; one complete case is unnecessarily escalated. Institution-name exact extraction remains 25.0% and programme 51.82%. Shared synthetic rendering mechanisms limit generalization. No real issuer/forgery/legal accuracy, human time saving or competitor superiority follows from these results.

[Raw candidate predictions](../benchmarks/v2_results/candidate2-test/application_predictions.jsonl) · [Baseline summary](../benchmarks/v2_results/baseline-test/summary.json) · [Candidate summary](../benchmarks/v2_results/candidate2-test/summary.json) · [Metric definitions](sih_presentation_assets/REPRODUCE.md#metric-definitions)
