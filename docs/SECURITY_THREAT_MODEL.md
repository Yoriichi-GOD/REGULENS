# Security controls and remaining gaps

Threat boundary: synthetic loopback prototype. Open demo role selection is intentional for acceptance testing and unsuitable for real records or public hosting.

| Threat | Implemented control / evidence | Remaining gap |
|---|---|---|
| Cross-institution access | Server resource checks for application/document/preview/export; negative tests | Real tenant provisioning and federated identities |
| Role escalation | Backend-issued role sessions; officer cannot change policy, auditor cannot write | Anyone local can select a demo identity; production auth absent |
| Session theft | Random tokens, HttpOnly SameSite cookie, 8-hour backend expiry | HTTPS, CSRF token, rate limits and identity lifecycle for production |
| MIME spoof / path traversal | Extension + magic allowlist, display-only basename, hash storage | Full antivirus/CDR integration absent |
| Malicious/giant PDF | Reject encrypted/active/embedded content, page/pixel/object caps, parser subprocess and 75s timeout | OS-enforced memory quota and sandbox process identity absent |
| Decompression bomb | Pixel budget and Pillow decompression warnings treated as errors | Full adversarial fuzzing and compressed-object memory controls absent |
| Document prompt injection | No LLM/tool execution from documents; explicit adversarial fixture | Optional future VLM must maintain this boundary |
| Forged issuer payload | Canonical HMAC test, changed-payload failure, mock/live separation | Real issuer trust roots, credentials, revocation and signed API validation absent |
| Overconfident outcomes | Preliminary states only, missing critical fields abstain, outage never verified | Human-calibrated real-world false-positive thresholds absent |
| XSS / SSRF / rebinding | React escaping, no document HTML execution, no runtime document-directed network, local Host/Origin restriction | Comprehensive CSP and penetration test absent |
| Audit tampering | Append-only triggers, serialized concurrent hash linkage, historical snapshots | Administrator can edit files; no immutable external log |
| Retention / secrets | Originals outside static assets; demo key/runtime excluded from source; synthetic-only fixtures | Automated retention/deletion workflow, key vault, encryption at rest absent |

Tests in backend/tests exercise the listed implemented denials and guards. Browser tests independently confirm read-only behavior. This is a bounded prototype security assessment, not a certification. OWASP reference: https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html and https://genai.owasp.org/llmrisk/llm01-prompt-injection/ .
