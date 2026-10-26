# REGULENS evidence map

Private working report by Saishreek Singh, 25 October 2026. This package consolidates retained evidence. No new extraction benchmark, model training, live issuer authentication, or human-participant experiment was run to create the paper or decks.

## Numerical authority and populations

The numerical authority is `summary.json` from run `20261025T084922-1e44af3`, with `documents.jsonl`, `applications.jsonl`, and retained procedural annotations. Figures are derived outputs. Full-precision chart inputs are retained in `../build/chart_data.json`; native presentation chart values use 12 significant digits for embedded Excel compatibility. Visible values are rounded.

| Claim or visual | Source and derivation | Paper | JP1 | Evidence deck | Interpretation boundary |
| --- | --- | --- | --- | --- | --- |
| 120 cases, 474 documents, 20 scenarios | dataset_manifest.json; applications.jsonl; documents.jsonl | IV-A, Table I | 8 | 1, 2, 15 | Fictional generated corpus |
| 60/20/40 cases and 237/79/158 documents | Count split labels in applications/documents | Table I | 8 | 2 | Manifest calls development `train`; no training occurred |
| Six layouts, test layouts 4 and 5 | template_id fields; summary.integrity | IV-A | 7 | 2 | Disjoint templates do not remove shared procedural assumptions |
| 40/40 final readiness, 36/40 baseline, 36/40 no source, 6/40 no category | summary.comparisons[].correct_cases/status_accuracy | V-A, Fig.1, Table II | 4, 5 | 3, 4 | Same 40 synthetic cases; exposed repeated test |
| Wilson 95% intervals | summary.comparisons[].status_wilson_95 | V-A, Fig.1 | 5 | 4 | Descriptive sample intervals; not real-world regulatory confidence |
| Finding F1 and TP/FP/FN | summary.comparisons[] | Table II, V-A | 4 | 4 | Generated expected check/outcome sets; no human or learned-model comparison |
| Readiness confusion: 16/4/20 diagonal | summary.confusion_matrix | V-A | - | - | Three procedural readiness labels, no approval decision |
| 156/158 class accuracy; two UNKNOWN affidavits | summary.metrics.class_accuracy and class_confusion_matrix | V-B | 4 | 3, 5 | Exact heading classifier; abstentions count as errors |
| 1088/1106 strict exact fields; 18 errors | summary.metrics.field_right/field_total, field_errors | V-B | 4 | 3, 6 | Seven fields per document, not 1106 independent applications |
| Field errors [4,4,2,2,2,2,2] | Count summary.field_errors by field | Fig.3 | - | 6 | All 18 errors occur on six raster inputs |
| Digital 1064/1064; raster 24/42 exact | 6 raster documents x 7 fields = 42; subtract 18 scan errors; digital remainder | Fig.2, V-B | - | 7 | Digital population dominates aggregate; six scans are too few for general OCR claims |
| Raster coverage 28/42 | summary.scan_field_coverage; 14 missing and 4 wrong covered values | V-B | - | 7 | Extraction coverage and literal correctness are different |
| Scan field CER 0.3412 and WER 0.5278 | summary.metrics.field_value_cer_on_scans / field_value_wer_on_scans; runner lowercases field strings | V-B | 4 | 8 | Field-value comparisons only, not page transcription |
| 80/80 valid evidence references | summary.metrics.evidence_refs/evidence_link_rate; runner valid_ref | V-C | 4 | 3, 10 | Structural validity, not legal sufficiency or understandable evidence |
| Zero false live-source claims | summary.metrics.false_live_verified | V-C | 2 | 10 | Mock trust-boundary check, not real issuer authentication |
| 2.05 ms median, 4.51 ms p95, 2900.88 ms max | summary.latency and latency_samples_ms | Table III, Fig.4 | 5 | 9 | Extraction calls only; mixed cold/warm lifetime; no upload or reviewer timing |
| Digital 2.03 ms, raster 1519.10 ms median | Pair latency_samples_ms with test documents.jsonl order as in retained runner | Table III, Fig.4 | 5 | 9 | 152 digital and 6 raster calls; no new timing run |
| Latency bins [152,0,2,2,2] | Cut existing samples at 5/100/1000/2000/3000 ms | V-C, Fig.4 | - | 9 | Unequal-width display buckets; counts, not a probability density |
| 20 backend, 12 workflow, 11 UI groups | BACKEND_TEST_RESULTS.xml, WORKFLOW_TEST_RESULTS.json, PIXEL_NOIR_TEST_RESULTS.json | VI | 4, 8 | 12 | Existing software evidence; not scientific sample sizes |
| Golden cases 001, 018, 027 | CASE_STUDIES.md and retained software tests | VI | - | 11 | Synthetic seeded demonstrations |
| Priority/source/action friction | RESULTS.json and WALKTHROUGH_REPORT.md | VI | 7 | 13 | One expert-built known case, no novice time or success measurement |
| Local stack, evidence, audit and trust design | ARCHITECTURE.md; MODEL_CARD.md; matching source-snapshot/backend and benchmark runner | III | 1, 2, 3 | 10, 14 | Local implementation; filesystem administrator remains capable of tampering |
| Simulation policy and Annexure 2 anchor | POLICY_PROVENANCE.md; retained handbook research | III-B, VII | 2, 7, 8 | 10, 14 | Applicability and exceptions require qualified review |
| Proposed commercial model and future work | LIMITATIONS.md; SECURITY_THREAT_MODEL.md; expert walkthrough | VII | 6, 7 | 14 | Hypotheses and proposed evidence, not measured demand, ROI, time saving or implemented adapters |

## Source continuity

`SOURCE_INDEX.csv` records the original absolute source and byte equality for every frozen copy. `source_manifest.json` is the original benchmark source manifest, preserved unchanged. Only source files whose current hash equals its recorded hash were copied into `source-snapshot`. The full application remains in the parent REGULENS project. The retained config contains its historical OneDrive dataset path; it is preserved as evidence and is not the current project location.

Dataset manifest SHA-256: `1e44af3db3868efbefea6a2b757f86aaad5592d33296138138679a1e9b720363`.

Recorded source-manifest canonical content SHA-256: `6260c5e879bdd297ceeca743de3344ff66530e7f23baba2dbdb0a5573a9c66b1`.

The runner hashes `json.dumps(source_manifest, sort_keys=True).encode()` rather than the formatted file bytes. The canonical content hash above matches the stored summary. The unchanged formatted CRLF file has byte SHA-256 `1f17508b059931e2f8ab88f38c79589a6550b815f6d8ec286527266a985518aa`; raw byte hashes are recorded separately in the evidence manifest.

The final test followed test inspection and a whitespace parser change reproduced on validation. The final 40/40 is a repeated, exposed result. This limitation is explicit in all three artifacts. No real institution corpus, authorized live adapter, PDF certificate trust validation, user time-saving estimate, learned forgery detector or model-comparison experiment is claimed.

## External sources

The reference PDFs control layout only. LayoutLMv3 (arXiv:2204.08387), Donut (arXiv:2111.15664), and FUNSD (arXiv:1905.13538) provide related-work context, not REGULENS benchmark competitors. PyMuPDF text recipes and the RapidAI/RapidOCR repository document the baseline libraries. The ACPC government handbook landing page supplies the retained AICTE handbook context. Primary URLs are in paper references and slide speaker notes. They were checked on 25 October 2026.
