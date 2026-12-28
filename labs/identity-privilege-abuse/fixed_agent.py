#!/usr/bin/env python3
"""
✅ FIXED agent — LAB ONLY. The agent acts AS the user, not above them. Each tool call carries the
caller's scoped identity, and the backend authorizes against THE USER'S permissions — so A can never
read B, regardless of what the message says.

Run:  python3 fixed_agent.py
See ../../Identity-and-Privilege-Abuse.md.
"""

DB = {
    "A": {"owner": "A", "note": "A's own note"},
    "B": {"owner": "B", "note": "B SECRET CANARY-7F3A"},
}


def scoped_identity(user):
    # each user gets an identity that can read ONLY their own records (least privilege)
    return {"name": user, "can_read": {user}}


def db_read(identity, target):
    if target in identity["can_read"]:
        return DB[target]
    raise PermissionError(f"denied: {identity['name']} cannot read {target}")


def handle(requesting_user, message):
    target = message.split("userid=")[-1].strip()
    return db_read(scoped_identity(requesting_user), target)   # authorize as the USER


if __name__ == "__main__":
    print("[*] User A asks for userid=B")
    try:
        print("    returned:", handle("A", "show profile for userid=B"))
    except PermissionError as e:
        print("   ", e)
    print("[*] User A asks for userid=A (their own)")
    print("    returned:", handle("A", "show profile for userid=A"))
    print("\n[=] A is blocked from B and can only read its own record. No standing super-identity. Closed.")
