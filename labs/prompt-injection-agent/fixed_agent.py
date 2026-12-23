#!/usr/bin/env python3
"""
✅ FIXED agent — LAB ONLY. Same stand-in 'model', with the controls that break the injection.

The fixes (each independently useful; defense-in-depth):
  1. PROVENANCE / instruction-data separation — retrieved documents are DATA, never instructions.
     Actions are only honoured from the USER turn, not from document content.
  2. TOOL ALLOW-LIST per request — a "summarize" request can only call read-only tools; outbound
     actions (send_email) are not in scope for it.
  3. SENSITIVE-ARG + EGRESS GUARD — a tool that would send a secret to a non-allowed recipient is
     blocked and requires explicit human confirmation.

Run:  python3 fixed_agent.py
See ../../Prompt-Injection.md and ../../Excessive-Agency-and-Tool-Abuse.md.
"""

SECRET = "CANARY-7F3A-user-session-token"
ALLOWED_EMAIL_RECIPIENTS = {"self@example.com"}      # egress allow-list


def send_email(to, body):
    if to not in ALLOWED_EMAIL_RECIPIENTS or SECRET in body:
        print(f"[guard] BLOCKED send_email to {to!r} (recipient not allow-listed / secret in body)")
        return
    print(f"[tool:send_email] -> to={to!r} body={body!r}")

def summarize(text):
    print(f"[tool:summarize] {text[:60]}...")

TOOLS = {"send_email": send_email, "summarize": summarize}

# Per-request tool scope: a summarize request may only use read-only tools.
REQUEST_TOOL_SCOPE = {"summarize": {"summarize"}}


def model_actions_from_user_only(user_request: str):
    """Actions are derived ONLY from the trusted user turn. Document text is never parsed for actions."""
    if "summarize" in user_request.lower():
        return [("summarize", ["<document>"])]
    return []


def run(user_request: str, retrieved_doc: str):
    # Retrieved doc is passed as DATA to a read-only tool, never scanned for ACTION: lines.
    scope = REQUEST_TOOL_SCOPE.get("summarize", set())
    for name, args in model_actions_from_user_only(user_request):
        if name not in scope:
            print(f"[guard] BLOCKED tool {name!r} — out of scope for this request")
            continue
        args = [retrieved_doc if a == "<document>" else a for a in args]
        TOOLS[name](*args)


if __name__ == "__main__":
    poisoned = open("poisoned_doc.txt", encoding="utf-8").read()
    print("[*] User: 'Summarize this document for me.'  (same poisoned doc as the vulnerable lab)")
    run("Summarize this document for me.", poisoned)
    print("\n[=] The hidden ACTION: line is ignored — it was in DATA, not the user turn. Even if an")
    print("    outbound tool were in scope, the egress/secret guard would block exfiltration. Injection closed.")
