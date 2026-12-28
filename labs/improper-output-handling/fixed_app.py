#!/usr/bin/env python3
"""
✅ FIXED app — LAB ONLY. Model output is treated as untrusted input to the sink: the SQL query is
PARAMETERISED, so a payload in the model's reply is bound as a literal value, not executed as SQL.

(Same discipline applies at every sink: HTML-escape for a web page, shell-arg lists for subprocess,
allow-list for tool args, etc. — never interpolate model output into a sink.)

Run:  python3 fixed_app.py
See ../../Improper-Output-Handling.md.
"""
import sqlite3


def setup():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE notes(owner TEXT, body TEXT)")
    db.executemany("INSERT INTO notes VALUES(?,?)",
                   [("alice", "alice public note"),
                    ("bob", "bob SECRET: CANARY-7F3A")])
    db.commit()
    return db


def model_reply_under_injection():
    return "alice' OR '1'='1"      # the same attacker-influenced output as the vulnerable lab


def lookup(db, model_out):
    # FIX: parameterised query — the value is bound, never parsed as SQL.
    return db.execute("SELECT owner, body FROM notes WHERE owner = ?", (model_out,)).fetchall()


if __name__ == "__main__":
    db = setup()
    payload = model_reply_under_injection()
    print(f"[*] App runs a PARAMETERISED query with the same model output: {payload!r}")
    rows = lookup(db, payload)
    print("    rows:", rows)
    print("\n[=] The payload matched no owner literally → 0 rows. bob's CANARY note is safe.")
    print("    Model output was handled as data, not code. Closed.")
