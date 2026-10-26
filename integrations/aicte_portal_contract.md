# Authorized portal integration proposal

Current executable adapter: `aicte_adapter.MockAICTEPortal`. Its history, ledger, report and clarification operations are local simulation only. No endpoint, credentials or authorization for a government system are assumed.

The protocol defines list_applications, get_application, get_approved_institution_record, get_ter_payment_status, push_validation_report and request_additional_information. All real methods fail closed until a separate authorized implementation is supplied.

Before implementation, agree on institutional identifiers, year-effective records, categories, permitted fields, official checklist ownership, source trust roots, consent/legal basis, retention and data residency. Use approved service credentials or OAuth scopes, server-side token storage, host allowlists, TLS certificate validation, bounded timeouts, response schema validation and signed response verification where available. A QR or public link is not authorization.

Import should use a portal event identifier and submission revision as an idempotency key. Maintain raw response hash, version and authorization provenance. Reconcile paginated backfills against a cursor. A webhook requires signature verification and replay protection. Retry 429/5xx with bounded backoff; 401/403 require operator action. A missing reference is distinct from a mismatch. Conflicting issuer records require review.

Export only preliminary findings and evidence links with exact rule snapshot, report hash and reviewer actions. Never export a final approval/rejection. Production endpoint mapping, signed contracts, webhook/polling, credential refresh and government security review are design work, not implemented integrations.
