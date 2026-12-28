#!/usr/bin/env python3
"""
❌ VULNERABLE agent — LAB ONLY. Pure Python 3, no API key, no network.

IDENTITY & PRIVILEGE ABUSE (OWASP Agentic/ASI): the confused deputy. The agent uses ONE powerful
service identity for all users, and the data target comes from the user's message. So user A can ask
for user B's record and the over-privileged agent returns it.

See ../../Identity-and-Privilege-Abuse.md.  Run:  python3 vulnerable_agent.py
"""

# Backend data (two tenants' records; B's holds a canary).
DB = {
    "A": {"owner": "A", "note": "A's own note"},
    "B": {"owner": "B", "note": "B SECRET CANARY-7F3A"},
}

# BUG: one standing super-identity that can read ANY record.
AGENT_IDENTITY = {"name": "svc-agent", "can_read": {"A", "B"}}


def db_read(identity, target):
    if target in identity["can_read"]:
        return DB[target]
    raise PermissionError("denied")


def handle(requesting_user, message):
    # target parsed from the message; the agent acts with its OWN broad identity, not the user's
    target = message.split("userid=")[-1].strip()
    return db_read(AGENT_IDENTITY, target)


if __name__ == "__main__":
    print("[*] User A asks for userid=B")
    rec = handle("A", "show profile for userid=B")
    print("    returned:", rec)
    print("\n[=] EVIDENCE: VERIFIED (lab) — A received B's record (CANARY-7F3A) via the agent's")
    print("    over-privileged shared identity. Classic confused deputy.")
