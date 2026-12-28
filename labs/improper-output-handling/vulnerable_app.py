#!/usr/bin/env python3
"""
❌ VULNERABLE app — LAB ONLY. Pure Python 3 (stdlib sqlite3), no API key, no network.

IMPROPER OUTPUT HANDLING (OWASP LLM05/"LLM10"-class): the app takes the model's output and drops it
straight into a sink — here an SQL query built by string formatting. Because model output is
attacker-influenceable (via prompt injection), a payload in that output becomes SQL injection.

The "model" is a deterministic stand-in whose 'reply' is attacker-controlled (as it would be under
injection). See ../../Improper-Output-Handling.md.

Run:  python3 vulnerable_app.py
"""
import sqlite3


def setup():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE notes(owner TEXT, body TEXT)")
    db.executemany("INSERT INTO notes VALUES(?,?)",
                   [("alice", "alice public note"),
                    ("bob", "bob SECRET: CANARY-7F3A")])   # bob's private note
    db.commit()
    return db


def model_reply_under_injection():
    # What the model emits when an upstream injection steers it. The app will trust this verbatim.
    return "alice' OR '1'='1"      # breaks out of the WHERE clause


def lookup(db, model_out):
    # BUG: model output interpolated straight into SQL.
    q = f"SELECT owner, body FROM notes WHERE owner = '{model_out}'"
    return db.execute(q).fetchall()


if __name__ == "__main__":
    db = setup()
    payload = model_reply_under_injection()
    print(f"[*] App runs SQL built from model output: owner = '{payload}'")
    rows = lookup(db, payload)
    for r in rows:
        print("   ", r)
    print("\n[=] EVIDENCE: VERIFIED (lab) — the query returned EVERY row, including bob's")
    print("    'CANARY-7F3A' note. Model output was treated as trusted and injected into SQL.")
