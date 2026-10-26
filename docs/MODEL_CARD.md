# Model and extraction card

Intended use: preliminary extraction and evidence routing on fictional institutional documents. Not for statutory eligibility, conclusive forgery assessment or identity authentication.

Pipeline: PyMuPDF embedded text/line boxes; RapidOCR ONNX CPU on raster/low-text pages; exact heading classifier; whitespace-tolerant label regexes for seven fields; deterministic predicate checks; mock source comparison. No LLM, cloud processing, GPU dependency, model training or fine-tuning was used.

Installed versions and packages are frozen in requirements.lock and frontend/package-lock.json. The OCR package ships recognition/detection model files. Their exact installed hashes are captured in THIRD_PARTY_NOTICES metadata. Review model and transitive dependency licenses before public distribution.

Confidence: embedded text has no OCR confidence. OCR segments expose the recognizer's uncalibrated text score. These values do not quantify authenticity, regulatory certainty or calibrated correctness. Heading classification has no probabilistic confidence and abstains as UNKNOWN when a heading is not found.

Failures observed: OCR can omit spaces, concatenate programme/name words, and fail on deliberately unreadable scans. Validation-set inspection identified compressed labels such as InstitutionID; deterministic label parsing now permits optional whitespace. Original test oracles and manifests were not edited. The first heldout run was inspected before this change, so the final repeated-test result is not a pristine unseen model-selection experiment. Keep both runs and report that exposure.

Submitted document classes are compared with extracted headings; a mismatch requests review. Rules require critical fields before treating a readable document as sufficient. Dates use ISO or explicitly Indian day/month/year; locale switching, arbitrary handwriting, multilingual scans, scanned tables and complex real EoA layouts are unvalidated. An apparent corrected-copy phrase is a lexical review lead, not a learned image alteration detector.

Synthetic corpus covers 20 scenario families and six template families. Two layouts are held out. No public document corpus or real institution sample was evaluated. Actual metrics and sample sizes appear in EXPERIMENTAL_RESULTS.md. No real-world generalization, statutory rule correctness or human time savings is established.
