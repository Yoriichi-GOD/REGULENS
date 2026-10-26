# Actual experimental results

| Measurement | Actual result | Denominator / scope |
|---|---|---|
| Preliminary status accuracy | 100.0% | 40 synthetic cases |
| Status macro-F1 | 1.0000 | 3 readiness classes |
| Finding micro precision / recall / F1 | 1.0000 / 1.0000 / 1.0000 | Unique check:outcome sets per case |
| Field strict exact match | 98.37% | 1088 / 1106 field values |
| Heading-class accuracy | 98.73% | 158 documents |
| Structural evidence reference validity | 100.0% | 80 references |
| False live-source verification claims | 0 | All mock attempts |
| Scan field-value CER / WER | 0.3412 / 0.5278 | 6 raster inputs, includes unreadable scans |
| Document extraction median / p95 | 2.05 / 4.51 ms | 158 mixed digital/scan timings |
| Human time saved | Not measured | No human study |


| Pipeline | Correct cases | Finding F1 | Status 95% Wilson interval |
|---|---|---|---|
| Embedded-text baseline | 36/40 | 0.9375 | [0.7695, 0.9604] |
| OCR + evidence checks | 40/40 | 1.0000 | [0.9124, 1.0000] |
| Ablation: no issuer source | 36/40 | 0.8889 | [0.7695, 0.9604] |
| Ablation: no category filter | 6/40 | 0.6383 | [0.0706, 0.2907] |

Run `20261025T084922-1e44af3`. Dataset SHA-256 `1e44af3db3868efbefea6a2b757f86aaad5592d33296138138679a1e9b720363`. Source manifest SHA-256 `6260c5e879bdd297ceeca743de3344ff66530e7f23baba2dbdb0a5573a9c66b1`. The run directory includes exact per-file source hashes, configuration, environment, predictions and failure rows. Runtime: Windows-11-10.0.26200-SP0, Python 3.12.14, 32 logical CPU cores, 23.05 GiB RAM. No GPU or paid model API used.

The original heldout result was inspected before the deterministic OCR-label whitespace fix. A validation-set inspection reproduced the same problem. No oracle or test manifest was changed, but the final test is a repeat evaluation and cannot support pristine unseen model-selection claims. Earlier runs are retained. Character/word error counts are derived from extracted field values, not full-page transcription. Latencies mix digital and scan inputs, use a shared in-process OCR engine and include cold initialization; p95 is dominated by digital inputs. They are not uncached HTTP upload or human-review latency.

Synthetic procedural oracles; two held-out layouts, no human gold-label review, no real institution documents. CER/WER measure extracted field values on six scan fixtures, not full-page transcription. Evidence-link metric checks structure, not legal sufficiency. No model training or real-world compliance accuracy claim.

## Failure analysis

Deliberately unreadable affidavits cause missed fields and UNKNOWN classification. Some legible scan text concatenates words in names/programmes, so strict exact match remains lower than critical-field coverage. These are stored in failures.csv and error_gallery/index.html. There is no full-page OCR benchmark, learned tamper model, calibrated AUROC/PR-AUC, public-dataset score or human workload study. Structural source pointers are checked for document/page/box existence, not legal sufficiency. Perfect procedural readiness scores do not validate the policy interpretation.
