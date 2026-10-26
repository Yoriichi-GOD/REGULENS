# REGULENS benchmark A-K scorecard

26 October 2026. Same-file final-test comparison, selected candidate frozen before test predictions. All labels are procedural synthetic oracles; this is not real regulatory/forensic accuracy.

Baseline: preserved original parser/validator source. REGULENS: candidate 2, same pretrained OCR weights and predicates. Development and validation outputs are retained separately. Git commit: **NOT AVAILABLE** (no Git repository). Source/dataset freeze: [CANDIDATE_V2_FREEZE.json](CANDIDATE_V2_FREEZE.json).

Exact test commands:

```powershell
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split test --engine baseline --source-root .runtime/overnight-20261026/baseline-source --out benchmarks/v2_results/baseline-test
.venv\Scripts\python.exe benchmarks/challenge_v2.py --split test --engine candidate --source-root . --out benchmarks/v2_results/candidate2-test
```

Those output directories already exist and are immutable. Reproduction must choose new output names. Raw B/C = `benchmarks/v2_results/baseline-test` and `benchmarks/v2_results/candidate2-test`; each has document/application predictions, source attempts and summary. Full machine-readable table: [CSV](sih_presentation_assets/raw/BENCHMARK_A_K.csv).

## A OCR performance

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| all full_page_cer (error rate) | 6.39% | 6.39% | 384 | v2 frozen test | B/C raw/summary |
| all full_page_wer (error rate) | 53.22% | 53.22% | 384 | v2 frozen test | B/C raw/summary |
| all field_value_cer (error rate) | 12.08% | 3.54% | 384 | v2 frozen test | B/C raw/summary |
| all field_value_wer (error rate) | 41.23% | 33.75% | 384 | v2 frozen test | B/C raw/summary |
| clean_scan full_page_cer (error rate) | 5.52% | 5.52% | 53 | v2 frozen test | B/C raw/summary |
| clean_scan full_page_wer (error rate) | 58.84% | 58.84% | 53 | v2 frozen test | B/C raw/summary |
| clean_scan field_value_cer (error rate) | 9.32% | 2.31% | 53 | v2 frozen test | B/C raw/summary |
| clean_scan field_value_wer (error rate) | 37.74% | 31.45% | 53 | v2 frozen test | B/C raw/summary |
| degraded_scan full_page_cer (error rate) | 7.67% | 7.67% | 282 | v2 frozen test | B/C raw/summary |
| degraded_scan full_page_wer (error rate) | 61.41% | 61.41% | 282 | v2 frozen test | B/C raw/summary |
| degraded_scan field_value_cer (error rate) | 13.47% | 4.39% | 282 | v2 frozen test | B/C raw/summary |
| degraded_scan field_value_wer (error rate) | 47.96% | 40.06% | 282 | v2 frozen test | B/C raw/summary |

Scope: Full-page and normalized field value populations differ; lower is better; degraded includes unreadable.

## B Document classification

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| document class accuracy (proportion) | 32.55% | 98.96% | 384 | v2 frozen test | B/C raw/summary |
| document class macro F1 (F1) | 0.4651 | 0.9953 | 384 | v2 frozen test | B/C raw/summary |
| EOA_LETTER precision (proportion) | 100.00% | 100.00% | 100 | v2 frozen test | B/C raw/summary |
| EOA_LETTER recall (proportion) | 13.00% | 100.00% | 100 | v2 frozen test | B/C raw/summary |
| EOA_LETTER f1 (proportion) | 23.01% | 100.00% | 100 | v2 frozen test | B/C raw/summary |
| AFFIDAVIT precision (proportion) | 100.00% | 100.00% | 88 | v2 frozen test | B/C raw/summary |
| AFFIDAVIT recall (proportion) | 95.45% | 95.45% | 88 | v2 frozen test | B/C raw/summary |
| AFFIDAVIT f1 (proportion) | 97.67% | 97.67% | 88 | v2 frozen test | B/C raw/summary |
| NOC precision (proportion) | 100.00% | 100.00% | 92 | v2 frozen test | B/C raw/summary |
| NOC recall (proportion) | 11.96% | 100.00% | 92 | v2 frozen test | B/C raw/summary |
| NOC f1 (proportion) | 21.36% | 100.00% | 92 | v2 frozen test | B/C raw/summary |
| ACCREDITATION_CERTIFICATE precision (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| ACCREDITATION_CERTIFICATE recall (proportion) | 13.54% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| ACCREDITATION_CERTIFICATE f1 (proportion) | 23.85% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| FLOOR_PLAN precision (proportion) | 100.00% | 100.00% | 8 | v2 frozen test | B/C raw/summary |
| FLOOR_PLAN recall (proportion) | 50.00% | 100.00% | 8 | v2 frozen test | B/C raw/summary |
| FLOOR_PLAN f1 (proportion) | 66.67% | 100.00% | 8 | v2 frozen test | B/C raw/summary |

Scope: Five truth classes; UNKNOWN is abstention.

## C Field extraction

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| all fields strict_exact (field value proportion) | 69.23% | 81.59% | 2684 | v2 frozen test | B/C raw/summary |
| all fields precision (field value proportion) | 75.96% | 82.45% | 2684 | v2 frozen test | B/C raw/summary |
| all fields recall (field value proportion) | 69.23% | 81.59% | 2684 | v2 frozen test | B/C raw/summary |
| all fields f1 (field value proportion) | 72.44% | 82.02% | 2684 | v2 frozen test | B/C raw/summary |
| critical fields exact (field value proportion) | 82.20% | 98.90% | 1916 | v2 frozen test | B/C raw/summary |
| valid_through exact (field value proportion) | 25.52% | 98.96% | 384 | v2 frozen test | B/C raw/summary |
| approved_intake exact (field value proportion) | 94.79% | 98.96% | 384 | v2 frozen test | B/C raw/summary |

Scope: Wrong nonempty field counts FP and FN; missing field FN; significant spaces retained. Critical set: institution_id,academic_year,intake,valid_through,reference. Explicit supported forms; grouped-thousands corpus coverage absent.

## D Missing-document identification

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| missing_document tp (count) | 8 | 8 | 96 | v2 frozen test | B/C raw/summary |
| missing_document fp (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| missing_document tn (count) | 88 | 88 | 96 | v2 frozen test | B/C raw/summary |
| missing_document fn (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| missing_document precision (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| missing_document recall (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| missing_document f1 (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |

Scope: Binary presence per application package, not per altered pixel.

## E Cross-document discrepancy detection

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| all_discrepancies tp (count) | 20 | 20 | 96 | v2 frozen test | B/C raw/summary |
| all_discrepancies fp (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| all_discrepancies tn (count) | 76 | 76 | 96 | v2 frozen test | B/C raw/summary |
| all_discrepancies fn (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| all_discrepancies precision (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| all_discrepancies recall (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| all_discrepancies f1 (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| identity tp (count) | 4 | 4 | 96 | v2 frozen test | B/C raw/summary |
| identity fp (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| identity tn (count) | 92 | 92 | 96 | v2 frozen test | B/C raw/summary |
| identity fn (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| identity precision (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| identity recall (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| identity f1 (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| year tp (count) | 4 | 4 | 96 | v2 frozen test | B/C raw/summary |
| year fp (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| year tn (count) | 92 | 92 | 96 | v2 frozen test | B/C raw/summary |
| year fn (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| year precision (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| year recall (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| year f1 (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| intake tp (count) | 12 | 12 | 96 | v2 frozen test | B/C raw/summary |
| intake fp (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| intake tn (count) | 84 | 84 | 96 | v2 frozen test | B/C raw/summary |
| intake fn (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| intake precision (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| intake recall (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| intake f1 (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |

Scope: Binary presence per application package, not per altered pixel.

## F Regulatory rule evaluation

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| implemented ACTIVE rule entries (rule entries) | 11 | 11 | 12 | v2 frozen test | B/C raw/summary |
| officially approved executable interpretations (rule entries) | 0 | 0 | 11 | v2 frozen test | B/C raw/summary |
| category/date rule-selection exact (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| incorrect rule activations (rule activations) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| correct manual-review routes (cases) | 48 | 52 | 52 | v2 frozen test | B/C raw/summary |

Scope: One additional DRAFT entry; not twelve certified legal requirements. One inspected research anchor is not official approval of a complete predicate. Independent procedural oracle, not authoritative legal correctness. Expected review from procedural labels.

## G Integrity and anomaly review leads

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| all_integrity tp (count) | 13 | 16 | 96 | v2 frozen test | B/C raw/summary |
| all_integrity fp (count) | 7 | 0 | 96 | v2 frozen test | B/C raw/summary |
| all_integrity tn (count) | 73 | 80 | 96 | v2 frozen test | B/C raw/summary |
| all_integrity fn (count) | 3 | 0 | 96 | v2 frozen test | B/C raw/summary |
| all_integrity precision (proportion) | 65.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| all_integrity recall (proportion) | 81.25% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| all_integrity f1 (proportion) | 72.22% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| all_integrity false_positive_rate (proportion) | 8.75% | 0.00% | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input tp (count) | 4 | 4 | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input fp (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input tn (count) | 92 | 92 | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input fn (count) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input precision (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input recall (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input f1 (proportion) | 100.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| duplicate_input false_positive_rate (proportion) | 0.00% | 0.00% | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator tp (count) | 1 | 4 | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator fp (count) | 4 | 0 | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator tn (count) | 88 | 92 | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator fn (count) | 3 | 0 | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator precision (proportion) | 20.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator recall (proportion) | 25.00% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator f1 (proportion) | 22.22% | 100.00% | 96 | v2 frozen test | B/C raw/summary |
| revision_indicator false_positive_rate (proportion) | 4.35% | 0.00% | 96 | v2 frozen test | B/C raw/summary |
| benign revision quotation false leads (cases) | 4 | 0 | 4 | v2 frozen test | B/C raw/summary |
| PR-AUC (not measured) | NOT MEASURED | NOT MEASURED | 96 | v2 frozen test | B/C raw/summary |

Scope: Binary presence per application package, not per altered pixel. Four held-out benign quotations; small, synthetic negative control. No continuous anomaly score and no real-forgery labels.

## H Mock-source verification

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| MATCHED_IN_DEMO_REGISTRY (attempts) | 228 | 319 | 356 | v2 frozen test | B/C raw/summary |
| MISMATCH_DETECTED (attempts) | 97 | 20 | 356 | v2 frozen test | B/C raw/summary |
| NOT_VERIFIABLE_WITH_AVAILABLE_EVIDENCE (attempts) | 15 | 1 | 356 | v2 frozen test | B/C raw/summary |
| SOURCE_UNAVAILABLE (attempts) | 16 | 16 | 356 | v2 frozen test | B/C raw/summary |
| attempts (attempts) | 356 | 356 | 356 | v2 frozen test | B/C raw/summary |
| average_response_construction_ms (ms) | 0.00 | 0.01 | 356 | v2 frozen test | B/C raw/summary |
| live_authorized_attempts (attempts) | 0 | 0 | 356 | v2 frozen test | B/C raw/summary |
| false_live_verified (attempts) | 0 | 0 | 356 | v2 frozen test | B/C raw/summary |
| offline attempts incorrectly confirmed (attempts) | 0 | 0 | 16 | v2 frozen test | B/C raw/summary |
| incorrect mock confirmations of claimed fields (attempts) | 0 | 0 | 356 | v2 frozen test | B/C raw/summary |
| partial mock matches missing identity (attempts) | 3 | 4 | 356 | v2 frozen test | B/C raw/summary |

Scope: Local MOCK records only; baseline and candidate attempt totals may differ. Construction timestamp precedes HMAC; not HTTP or authorized issuer latency. All offline attempts must remain SOURCE_UNAVAILABLE. Independent visible-field oracle for adapter-claimed fields only. Partial match does not establish identity/authenticity; missing critical identity remains review.

## I Preliminary readiness

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| readiness correct (cases) | 75 | 95 | 96 | v2 frozen test | B/C raw/summary |
| readiness exact (proportion) | 78.12% | 98.96% | 96 | v2 frozen test | B/C raw/summary |
| readiness macro F1 (F1) | 0.8215 | 0.9921 | 96 | v2 frozen test | B/C raw/summary |
| readiness micro precision (proportion) | 78.12% | 98.96% | 96 | v2 frozen test | B/C raw/summary |
| readiness micro recall (proportion) | 78.12% | 98.96% | 96 | v2 frozen test | B/C raw/summary |
| readiness micro f1 (proportion) | 78.12% | 98.96% | 96 | v2 frozen test | B/C raw/summary |
| incorrect preliminary complete (cases) | 4 | 0 | 96 | v2 frozen test | B/C raw/summary |
| missing-document false negatives (cases) | 0 | 0 | 96 | v2 frozen test | B/C raw/summary |
| structural evidence-reference validity (proportion) | 100.00% | 100.00% | 174 | v2 frozen test | B/C raw/summary |

Scope: Synthetic readiness, not approval accuracy. Only checks this procedural oracle; no real critical-deficiency guarantee. Different predicted findings yield different reference counts. Not legal sufficiency or semantic correctness.

## J System performance

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| extraction median_ms (ms) | 1,388.76 | 1,403.45 | 384 | v2 frozen test | B/C raw/summary |
| extraction p95_ms (ms) | 2,330.60 | 2,434.56 | 384 | v2 frozen test | B/C raw/summary |
| extraction max_ms (ms) | 4,160.35 | 4,193.34 | 384 | v2 frozen test | B/C raw/summary |
| first_ocr_call_ms (ms) | 4,160.35 | 4,193.34 | 1 | v2 frozen test | B/C raw/summary |
| peak_process_tree_rss_bytes (bytes) | 544247808 | 553832448 | 1 | v2 frozen test | B/C raw/summary |
| elapsed_seconds (seconds) | 547.57 | 554.97 | 1 | v2 frozen test | B/C raw/summary |
| cached ingest/check median_ms (ms) | 126.99 | 126.25 | 96 | v2 frozen test | B/C raw/summary |
| cached ingest/check p95_ms (ms) | 149.14 | 145.39 | 96 | v2 frozen test | B/C raw/summary |
| server startup to ready (ms) | NOT MEASURED | 1,675.86 | 1 | v2 development timing inputs | HTTP raw/summary |
| HTTP package median (ms) | NOT MEASURED | 11,706.10 | 6 | v2 development timing inputs | HTTP raw/summary |
| HTTP package p95 (ms) | NOT MEASURED | 19,915.21 | 6 | v2 development timing inputs | HTTP raw/summary |
| HTTP upload/extract per doc median (ms) | NOT MEASURED | 2,827.35 | 24 | v2 development timing inputs | HTTP raw/summary |
| HTTP server process tree peak RSS (bytes) | NOT MEASURED | 599224320 | 1 | v2 development timing inputs | HTTP raw/summary |
| HTTP digital median_ms (ms) | NOT MEASURED | 3,825.13 | 3 | v2 development timing inputs | HTTP raw/summary |
| HTTP digital p95_ms (ms) | NOT MEASURED | 3,903.06 | 3 | v2 development timing inputs | HTTP raw/summary |
| HTTP clean_scan median_ms (ms) | NOT MEASURED | 19,696.36 | 3 | v2 development timing inputs | HTTP raw/summary |
| HTTP clean_scan p95_ms (ms) | NOT MEASURED | 19,915.21 | 3 | v2 development timing inputs | HTTP raw/summary |

Scope: Direct extract, mixed first OCR initialization/warm calls on shared desktop. One process per engine,20/50ms sampling as documented; no server isolation guarantee. Extraction already cached; NOT end-to-end upload latency. Actual loopback HTTP creation, four sequential uploads with fresh bounded parser subprocess each, validation and PDF export. Six packages (three repeats per quality),24 documents. First server startup measured once. No warm OCR pool exists; subsequent HTTP requests reuse server but each OCR worker is cold. Shared desktop, no concurrency/load or human timing claim. Three four-document packages per quality, fresh parser per upload. Small synthetic sample;not human time.

## K Same-file baseline comparison

| Metric | Baseline | REGULENS | Sample size | Dataset | Evidence |
| --- | ---: | ---: | --- | --- | --- |
| same-file readiness change percentage points (percentage points) | 0.00 | 20.83 | 96 | v2 frozen test | B/C raw/summary |

Scope: Original parser/validator is the baseline; same pretrained OCR, no SOTA claim.

## Readiness per-class metrics

| Oracle class | Support | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| PRELIMINARY_COMPLETE | 36 | 100.00% | 97.22% | 0.9859 |
| INCOMPLETE | 8 | 100.00% | 100.00% | 1.0000 |
| REQUIRES_REVIEW | 52 | 98.11% | 100.00% | 0.9905 |

Readiness Wilson 95% interval: 94.33% to 99.82%. This interval reflects binomial uncertainty within this synthetic sample, not sampling of real institutions.

## Negative results and interpretation

Full-page CER/WER are not improved by source-line field interpretation; recognized raw text remains unchanged. Strict institution-name and programme extraction remains weak. OCR spacing/character substitutions and the known procedural corpus constrain interpretation. No expected-name dictionary or character guessing is used.

Wrong or unexpected cases:

```json
[
  {
    "case_id": "v2_test_00_3",
    "scenario": "clean",
    "expected": "PRELIMINARY_COMPLETE",
    "actual": "REQUIRES_REVIEW",
    "missed": [],
    "unexpected": [
      "issuer:NOT_VERIFIABLE_WITH_AVAILABLE_EVIDENCE"
    ]
  }
]
```

PR-AUC, real-forgery sensitivity, real issuer verification, official legal accuracy, minimum hardware, container operation, production load, independent user comprehension and manual time savings: **NOT MEASURED**. No improvement against LLM/human-only baselines is claimed.

## Runtime and reproduction

HTTP command: `.venv/Scripts/python.exe benchmarks/http_performance_v2.py`. It creates a new isolated store/server, processes six packages with four uploads each and exports real PDFs. It refuses to overwrite results. Source freeze and host configuration are retained in its summary. Every upload uses a new bounded parser subprocess; there is no warm OCR worker pool. Cached-ingestion timings in the large challenge are a different measurement.

Final-test CPU: 32 logical cores; RAM 23.05 GiB; Windows-11-10.0.26200-SP0; Python 3.12.14; GPU not used. Peak process-tree RSS is a sampled upper observation, not a guaranteed maximum allocation. Timing runs were sequential, on a shared desktop.

Dataset manifest SHA256: `a0cb68d246f4f0aec07f03fb4ebe1def489337f6bad306421293dc75ef3ef7f4`. See [protocol](BENCHMARK_V2_PROTOCOL.md), raw source hashes/environment and [reproduction guide](sih_presentation_assets/REPRODUCE.md).