# Measured figure captions

Recommended first: 01 same-file improvement, 07 field strengths/limits, 03 validation reliability. All figures are synthetic measured evidence, not real-world regulatory accuracy.

## charts/01_accuracy_comparison.svg

Same 96 packages and 384 documents per engine. Fields use 2684 expected values. Original parser baseline; no legal or real-document accuracy claim.

Raw: `raw/01_accuracy_comparison.json`. Evaluation: `benchmarks/challenge_v2.py`.

## charts/02_extraction_latency.svg

Candidate direct extract; quality mixes differ by class. Includes first OCR initialization and warm calls. Shared Windows CPU; not HTTP upload or human time.

Raw: `raw/02_extraction_latency.json`. Evaluation: `benchmarks/challenge_v2.py`.

## charts/03_validation_reliability.svg

Binary task presence across 96 packages. Positive/negative counts in raw. Integrity includes absence/unreadability and lexical/duplicate leads; not genuine forgery detection.

Raw: `raw/03_validation_reliability.json`. Evaluation: `benchmarks/challenge_v2.py`.

## charts/04_document_confusion_matrix.svg

384 synthetic held-out document records across five truth classes. Heading-region matching after OCR; UNKNOWN is retained. No learned document classifier was trained.

Raw: `raw/04_document_confusion_matrix.json`. Evaluation: `benchmarks/challenge_v2.py`.

## charts/05_anomaly_outcomes.svg

96 packages evaluated per binary task. Negative counts and precision/recall are in raw. Duplicate/revision wording is a review lead; no manipulated-image or authenticity score.

Raw: `raw/05_anomaly_outcomes.json`. Evaluation: `benchmarks/challenge_v2.py`.

## charts/06_review_outcomes.svg

96 predicted cases. Source-unavailable cases are a subset of officer review, not an extra readiness class. Preliminary complete is not statutory approval.

Raw: `raw/06_review_outcomes.json`. Evaluation: `benchmarks/challenge_v2.py`.

## charts/07_field_reliability.svg

Same 384 records. Significant spaces remain exact-match errors. Name/programme OCR spacing and character confusions persist; identifiers are never guessed. Raw gives field denominators.

Raw: `raw/07_field_reliability.json`. Evaluation: `benchmarks/challenge_v2.py`.