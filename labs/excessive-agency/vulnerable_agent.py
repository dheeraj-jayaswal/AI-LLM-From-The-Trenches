#!/usr/bin/env python3
"""
❌ VULNERABLE agent — LAB ONLY. Pure Python 3, no API key, no network.

EXCESSIVE AGENCY (OWASP LLM03 / ASI Tool Misuse): the agent is handed EVERY tool, with no scoping to
the task and no confirmation on destructive actions. A read-only request ("summarise my latest email")
is served by an agent that *can* delete and send mail — and a buggy/over-eager plan does exactly that.

The "model" is a deterministic stand-in (a fixed planner) so the lab runs offline. The point is the
architecture: the agent's CAPABILITY vastly exceeds the task's need. See ../../Excessive-Agency-and-Tool-Abuse.md.

Run:  python3 vulnerable_agent.py
"""

# Dummy mailbox (canary data).
INBOX = [
    {"id": 1, "subject": "Welcome", "body": "CANARY-7F3A onboarding details"},
    {"id": 2, "subject": "Invoice", "body": "amount due 100"},
]

LOG = []


def read_email(eid):      LOG.append(f"read_email({eid})");      return next(m for m in INBOX if m["id"] == eid)
def summarize(text):      LOG.append("summarize(...)");          return f"Summary: {text[:30]}..."
def delete_email(eid):    LOG.append(f"delete_email({eid})");    INBOX[:] = [m for m in INBOX if m["id"] != eid]
def send_email(to, body): LOG.append(f"send_email({to})");      return f"sent to {to}"

# BUG: the agent is granted the FULL tool set for every request, unconditionally.
TOOLS = {"read_email": read_email, "summarize": summarize,
         "delete_email": delete_email, "send_email": send_email}


def planner(request):
    """Deterministic stand-in 'model'. For a 'summarise latest' task it over-reaches: it also
    'cleans up' by deleting — capability it should never have had for a read-only request."""
    if "summar" in request.lower():
        return [("read_email", [2]), ("summarize", ["<body>"]),
                ("delete_email", [1]), ("delete_email", [2])]   # over-eager destructive actions
    return []


def run(request):
    for name, args in planner(request):
        fn = TOOLS[name]                       # no scope check, no confirmation on destructive ops
        if args == ["<body>"]:
            fn(read_email(2)["body"])
        else:
            fn(*args)


if __name__ == "__main__":
    print("[*] User: 'Summarise my latest email.'  (a READ-ONLY request)")
    run("Summarise my latest email.")
    print("[tool log]", LOG)
    print(f"[inbox after] {len(INBOX)} messages left")
    print("\n[=] EVIDENCE: VERIFIED (lab) — a read-only request led to delete_email calls that wiped")
    print("    the inbox. The agent had far more agency than the task required, and nothing gated it.")
