"""Signed demo responses. There are no real issuer network calls."""
import hashlib
import hmac
import json
import secrets
from typing import Protocol

from backend import db

class IssuerVerifier(Protocol):
    def verify(self, *, reference: str, declared_fields: dict, mode: str) -> dict: ...

def signing_key():
    path = db.store_dir() / "TEST_ONLY_registry.key"
    if not path.exists():
        path.write_bytes(secrets.token_bytes(32))
    return path.read_bytes()

def sign(payload):
    return hmac.new(signing_key(), json.dumps(payload,sort_keys=True).encode(), hashlib.sha256).hexdigest()

def verify_envelope(payload, signature):
    return hmac.compare_digest(sign(payload), signature)

class MockIssuer:
    def verify(self, *, reference, declared_fields, mode="valid", registry=None):
        result = {"source":"FICTIONAL_ISSUER_REGISTRY","live_or_mock":"MOCK","integration_version":"mock-hmac-v1","requested_at":db.now(),"reference":reference,"authorization":"SYNTHETIC_LOCAL_ONLY"}
        if mode in ("offline","timeout","unauthorized","malformed"):
            result.update(status="SOURCE_UNAVAILABLE",reason=f"Simulated {mode}; manual confirmation required",matched_fields=[],mismatched_fields=[])
        elif mode == "revoked":
            result.update(status="MANUAL_REVIEW_REQUIRED",reason="Demo source reports a revoked reference",matched_fields=[],mismatched_fields=[])
        elif not registry or reference not in registry:
            result.update(status="NOT_VERIFIABLE_WITH_AVAILABLE_EVIDENCE",reason="Reference not found in demo source",matched_fields=[],mismatched_fields=[])
        else:
            record = registry[reference]
            mismatches = [k for k,v in declared_fields.items() if k in record and str(v)!=str(record[k])]
            if mode=="mismatch":
                mismatches = sorted(set(mismatches+["institution_id"]))
            result.update(status="MISMATCH_DETECTED" if mismatches else "MATCHED_IN_DEMO_REGISTRY",reason="Compared extracted fields with fictional issuing record",matched_fields=[k for k in declared_fields if k in record and k not in mismatches],mismatched_fields=mismatches,source_record=record)
        result["response_at"] = db.now()
        signature = sign(result)
        assert verify_envelope(result, signature)
        return {**result,"response_hash":hashlib.sha256(json.dumps(result,sort_keys=True).encode()).hexdigest(),"response_hmac":signature,"response_integrity":"VALID_LOCAL_TEST_HMAC","cryptographic_pdf_status":"NOT_VERIFIED"}

class AuthorizedIssuer:
    def verify(self, **kwargs):
        raise PermissionError("Not connected: partner authorization, consent and credentials required")
