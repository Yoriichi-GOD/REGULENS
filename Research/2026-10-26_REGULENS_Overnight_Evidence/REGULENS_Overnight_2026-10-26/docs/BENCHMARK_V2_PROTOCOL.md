# REGULENS benchmark v2 protocol

Frozen before candidate parser tuning on 26 October 2026. Version 2 is an additional synthetic challenge, not replacement or deletion of version 1. No new model training, public-dataset score, regulatory correctness, real authenticity or human productivity claim.

## Population and split

240 fictional application packages in 24 predeclared scenario families: four development repeats (96 cases), two validation repeats (48), four final-test repeats (96). Development template IDs 0-3, validation 4-5, final test 6-9. Institution IDs, source references and file hashes must be disjoint. Visual generators share mechanisms despite disjoint template IDs; this is a known external-validity limit.

Documents cover EoA, affidavit, NOC, accreditation and plans where relevant. Include digital text, clean raster, small rotation, blur, low resolution, reduced contrast, JPEG artefacts and deliberately unreadable affidavit inputs. English only. Layout variants change font, field order, coordinates, headings and label aliases. Dates use ISO, slash day-first, named month and dash day-first forms. The printed legend specifies day-first for numeric non-ISO forms. Numeric intake includes plain and grouped representations.

Ground truth is explicit scenario logic independent of backend imports, not human regulatory adjudication. Missing records, conditional requirements, expired and invalid dates, identity/year/intake discrepancies, source unavailable/mismatch, duplicate input, explicit revision wording, benign quotation of revision wording, policy date boundaries, absent critical identifiers and prompt text are separately labelled. A benign transformation is not a forgery label.

## Leakage and exposure

The generator and data hashes are frozen in a new directory. Never overwrite that directory. Preserve raw baseline predictions from the original snapshot. Diagnose and tune using development only; validate the chosen candidate on validation. Freeze processing.py, service.py and policy hashes before opening final-test scores. Evaluate baseline and candidate on the same untouched final-test files once after that freeze. If final test reveals problems, preserve the result; further tuning requires a new corpus/version. Log any exposure explicitly. The author knows the scenario design; this is not an externally secret benchmark.

## Primary and secondary metrics

Primary: exact package readiness and finding-set precision/recall/F1. Secondary: class accuracy, macro F1 and per-class confusion; strict normalized field exact match, field value TP/FP/FN, critical/date/numeric fields; field-value and full-page CER/WER by quality stratum; missing-document and discrepancy outcomes; integrity-indicator outcomes including benign negative cases; mock source outcomes and unavailable false-confirmations; structural evidence links; rule selection against independent category/date oracle.

A wrong nonempty field counts as both FP and FN. A missing field is FN; an unsupported extra extracted field is FP. State normalization explicitly; strict text metrics must not silently remove significant spaces. Date/numeric canonicalization is separate from raw recognized text. Full-page transcription normalization only folds whitespace and case, retaining punctuation.

Integrity labels describe duplicate bytes and explicit declarations, never real-world forgery. PR-AUC is NOT MEASURED without a continuous detector score. Issuer results are MOCK and HMAC response integrity is separate from PDF signature trust. Rule provenance and verified official applicability are audited separately; generated rule-selection accuracy is not a validated legal outcome.

## Runtime measurements

Record per-document extraction with raw call timings and quality/type; total per-package ingestion+validation using cached extraction must be labelled as excluding OCR. Separately measure full HTTP upload/extraction/check/export on a bounded synthetic package sample, plus cold fresh parser processes and repeated warm calls, with n and peak process RSS scope. No claim for manual officer time. Same host, CPU, dependency lock and source snapshot recorded; no Git history exists, so commit is NOT AVAILABLE and source SHA256 is authoritative.

## Closure

Keep all failures, unavailable metrics and old results. Charts use raw JSON/CSV, sample counts and synthetic labels. Compare both systems under identical conditions. Do not select a better-looking score or change thresholds after seeing final-test results. Stop expansion at 07:15 IST and close by 07:45 IST.
