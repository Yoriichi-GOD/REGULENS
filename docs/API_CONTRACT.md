# Local API contract

Machine-readable schema: API_OPENAPI.json, captured from a running clean-store FastAPI app. Local interactive schema is at the launcher's printed API-docs URL.

Authenticate POST /api/v1/demo/session with role officer, policy_admin, auditor, applicant or demo. This is open synthetic identity selection, not production login. The server issues a random 8-hour bearer/session cookie. Applicant sessions bind one institution. Every application/document/preview/export route checks tenant ownership; write routes separately require role permission. Cookies are HttpOnly/SameSite Strict. Only loopback hosting is authorized for this setup.

Core sequence: POST /applications, POST /applications/{id}/documents (multipart file, document_type, replace), POST /applications/{id}/validate, inspect /applications/{id}, POST /findings/{id}/review (disposition + required reason), request rectification, resubmit, upload replacement and revalidate. Corrections use POST /documents/{id}/corrections and preserve previous interpretations before rerunning checks. Review actions do not generate an approval or rejection.

Validation accepts source_mode null/valid/offline/timeout/mismatch/revoked/unauthorized/malformed. All modes are local mock conditions. The returned issuer response contains a response hash, local test HMAC, source mode and separate unverified PDF signature status. Real integrations are disabled.

HTTP 401 means missing/expired identity, 403 means role/tenant denial, 404 missing resource, 409 workflow conflict/job already running, 422 invalid input/unsafe file. HTTP exceptions return code/detail/status/request_id/retryable. Pydantic request-validation errors retain FastAPI's native detail list. No success is returned for unimplemented operations. Most processing is synchronous; persistent job status/cancellation and universal RFC7807 errors remain work.

The current frontend consumes flexible JSON. Input schemas are Pydantic-backed, but fully generated frontend response types are not implemented. Integration protocol and authorization design are in integrations/aicte_portal_contract.md.
