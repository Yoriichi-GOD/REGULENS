# Limitations and prioritized remaining work

The implementation closes a functioning local vertical slice. It does not complete every stretch item in the master specification.

1. Acquire a consented, regulatory-reviewed real-document gold set and independently review simulation labels/rules. This is the largest validity gap: procedural synthetic scores are not deployment accuracy.
2. Expand scan evaluation by font/layout/resolution and report full-page OCR CER/WER plus field-specific coverage. Current CER/WER covers extracted field values only. Add geometric preprocessing only after a validation-set comparison demonstrates benefit. No LLM is needed to fix label spacing.
3. Add real PDF signature validation with a declared trust store, local signed/modified fixtures, and separate issuer trust. Current cryptographic test protects mock API response integrity, not PDF signatures.
4. Implement real issuer/portal adapters only after authorization and consent. All current source records are synthetic and locally signed.
5. Complete production identity, access provisioning, encryption, retention, sandbox memory quotas, rate limiting, vulnerability review and security audit before real data or hosting.
6. Add official amendment/conflict resolution, institution exceptions, approved category mapping, rule editor/diff and dual approval. Current lifecycle changes are limited to simulation statuses and retained run snapshots.
7. Implement PDF.js text layer, rotation/compare, larger small-screen type and a full WCAG contrast/keyboard audit. Layout checks cover three widths but do not certify WCAG AA.
8. Add persistent async ingestion jobs, cancellation/retry, idempotency tokens and response schema-generated frontend types. Current checks are synchronous and repeated validation intentionally creates a new auditable run.
9. Add learned/pixel-level alteration signals only with licensed data and measured benign-transform false positives. Current indicators are exact duplicate input and explicit revision wording.
10. Confirm official SIH deadline/text/template, adapt storyboard to team details, and record actual demo footage. PPTX and video are not delivered in this pass.

No FUNSD/SROIE samples were evaluated, no human time-savings study ran, no trained forgery detector exists, no physical infrastructure compliance is established, and no real source verified an institution. Docker configuration was validated but container build/start remains untested.
