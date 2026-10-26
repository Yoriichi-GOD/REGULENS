"""SQLite repositories. Original evidence and historical runs are retained."""
import hashlib
import json
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def now():
    return datetime.now(timezone.utc).isoformat()

def uid(prefix):
    return f"{prefix}_{uuid.uuid4().hex[:16]}"

def store_dir():
    p = Path(os.environ.get("REGULENS_DATA", ROOT / ".runtime" / "store"))
    p.mkdir(parents=True, exist_ok=True)
    return p

@contextmanager
def connection():
    db = sqlite3.connect(store_dir() / "regulens.sqlite", timeout=30)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA journal_mode=WAL")
    try:
        yield db
        db.commit()
    finally:
        db.close()

def init():
    with connection() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS migrations(version INTEGER PRIMARY KEY, applied TEXT);
        CREATE TABLE IF NOT EXISTS institutions(id TEXT PRIMARY KEY, body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS applications(id TEXT PRIMARY KEY, institution_id TEXT REFERENCES institutions(id), body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS documents(id TEXT PRIMARY KEY, application_id TEXT REFERENCES applications(id), body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS findings(id TEXT PRIMARY KEY, application_id TEXT REFERENCES applications(id), body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS verifications(id TEXT PRIMARY KEY, application_id TEXT REFERENCES applications(id), body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS records(id TEXT PRIMARY KEY, institution_id TEXT REFERENCES institutions(id), body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS reviews(id TEXT PRIMARY KEY, application_id TEXT REFERENCES applications(id), body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, application_id TEXT REFERENCES applications(id), body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY, body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS rulepacks(id TEXT PRIMARY KEY, body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT, application_id TEXT, actor TEXT, action TEXT, body TEXT, previous_hash TEXT, hash TEXT);
        CREATE TRIGGER IF NOT EXISTS audit_no_update BEFORE UPDATE ON audit BEGIN SELECT RAISE(ABORT, 'audit append-only'); END;
        CREATE TRIGGER IF NOT EXISTS audit_no_delete BEFORE DELETE ON audit BEGIN SELECT RAISE(ABORT, 'audit append-only'); END;
        """)
        db.execute("INSERT OR IGNORE INTO migrations VALUES(1,?)", (now(),))

TABLES = {"institutions", "applications", "documents", "findings", "verifications", "records", "reviews", "runs", "sessions", "rulepacks"}

def put(table, item, **foreign):
    assert table in TABLES
    columns = ["id", *foreign, "body"]
    values = [item["id"], *foreign.values(), json.dumps(item, sort_keys=True)]
    with connection() as db:
        db.execute(f"INSERT INTO {table} ({','.join(columns)}) VALUES ({','.join('?' for _ in values)}) ON CONFLICT(id) DO UPDATE SET body=excluded.body", values)
    return item

def get(table, id):
    assert table in TABLES
    with connection() as db:
        row = db.execute(f"SELECT body FROM {table} WHERE id=?", (id,)).fetchone()
    return json.loads(row[0]) if row else None

def all_items(table, **where):
    assert table in TABLES and set(where) <= {"application_id", "institution_id"}
    query = f"SELECT body FROM {table}"
    if where:
        query += " WHERE " + " AND ".join(f"{k}=?" for k in where)
    with connection() as db:
        rows = db.execute(query, list(where.values())).fetchall()
    return [json.loads(r[0]) for r in rows]

def audit(actor, action, application_id=None, **metadata):
    body = json.dumps(metadata, sort_keys=True)
    at = now()
    with connection() as db:
        db.execute("BEGIN IMMEDIATE")
        previous = db.execute("SELECT hash FROM audit ORDER BY id DESC LIMIT 1").fetchone()
        previous = previous[0] if previous else "GENESIS"
        digest = hashlib.sha256(json.dumps([previous, at, application_id, actor, action, body]).encode()).hexdigest()
        db.execute("INSERT INTO audit(at,application_id,actor,action,body,previous_hash,hash) VALUES(?,?,?,?,?,?,?)", (at,application_id,actor,action,body,previous,digest))

def events(application_id=None):
    with connection() as db:
        rows = db.execute("SELECT * FROM audit" + (" WHERE application_id=?" if application_id else "") + " ORDER BY id DESC", (application_id,) if application_id else ()).fetchall()
    return [{**dict(r), "metadata": json.loads(r["body"])} for r in rows]
