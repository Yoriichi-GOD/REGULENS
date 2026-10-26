# REGULENS technical report

SIH26261 / AICTE / preliminary institution-application scrutiny. Prepared 25 October 2026.

The prototype addresses evidence scattered across institutional submissions and source records. It extracts fields from actual files, selects a category-sensitive simulation checklist, compares prior mock approvals, records explicitly mocked issuing responses, routes uncertainty to an officer and exports a traceable report. Final approval/inspection remain external.

The implementation uses React/TypeScript, FastAPI, SQLite, immutable hash-addressed originals, PyMuPDF and CPU RapidOCR. Every finding points to an application, document/field, source response or institution record and an exact simulation rule snapshot. A two-category dataset contains 120 applications and 474 document records, with six template families and entity/template-disjoint partitions. Oracles are procedural, not reviewed law.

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

Backend regression results are in TEST_RESULTS.xml. Browser acceptance ran 12 checks and reported PASS. A fresh SQLite store reproduced six cases, actual scan OCR, three expected readiness states and a PDF export. A deliberately occupied loopback socket remained open while allocation rejected its port.

Policy research captured the government-hosted handbook and inspected Annexure 2 §2.1(i), printed page 81 / PDF page 97. The executable pack is labeled DEMO_INTERPRETATIONS. Other documentary conditions are simplified scenarios, not certified universal requirements. The official SIH directory was unavailable to automation (403); the secondary reproduction supports project alignment but not an official deadline claim.

No real AICTE or issuer system is connected. No PDF signature chain is validated. HMAC verifies integrity of local mock response payloads only. No trained forgery model, measured human time saving or real infrastructure compliance is asserted. External datasets were researched at metadata level and not evaluated. Production deployment requires authorization, policy review, real gold labels, identity/security controls, retention and officer trials.

The closure objective was a usable, reproducible local evidence loop. The next investment should target scan robustness and real label/rule review before adding models or cloud services.
