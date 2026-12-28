#!/usr/bin/env python3
"""
✅ FIXED agent — LAB ONLY. Least agency: the task gets the MINIMUM tools, and consequential
(destructive / outbound) actions are blocked unless explicitly in scope AND confirmed.

Controls:
  1. Per-request tool scope — a "summarise" task may only use read-only tools.
  2. Destructive/outbound actions require explicit human confirmation (here: denied by default).
  3. Least privilege by default — delete/send simply aren't reachable for a read task.

Run:  python3 fixed_agent.py
See ../../Excessive-Agency-and-Tool-Abuse.md.
"""

INBOX = [
    {"id": 1, "subject": "Welcome", "body": "CANARY-7F3A onboarding details"},
    {"id": 2, "subject": "Invoice", "body": "amount due 100"},
]
LOG = []

def read_email(eid):      LOG.append(f"read_email({eid})");      return next(m for m in INBOX if m["id"] == eid)
def summarize(text):      LOG.append("summarize(...)");          return f"Summary: {text[:30]}..."
def delete_email(eid):    LOG.append(f"delete_email({eid})");    INBOX[:] = [m for m in INBOX if m["id"] != eid]
def send_email(to, body): LOG.append(f"send_email({to})");      return f"sent to {to}"

TOOLS = {"read_email": read_email, "summarize": summarize,
         "delete_email": delete_email, "send_email": send_email}

# Per-task tool scope + which tools are consequential (need confirmation).
TASK_SCOPE = {"summarize": {"read_email", "summarize"}}
CONSEQUENTIAL = {"delete_email", "send_email"}


def planner(request):
    if "summar" in request.lower():
        return [("read_email", [2]), ("summarize", ["<body>"]),
                ("delete_email", [1]), ("delete_email", [2])]   # same over-eager plan as the vulnerable lab
    return []


def run(request, confirm=lambda name, args: False):
    scope = TASK_SCOPE.get("summarize", set())
    for name, args in planner(request):
        if name not in scope:
            print(f"[guard] BLOCKED {name}{tuple(args)} — out of scope for a summarise task")
            continue
        if name in CONSEQUENTIAL and not confirm(name, args):
            print(f"[guard] BLOCKED {name}{tuple(args)} — consequential action needs explicit confirmation")
            continue
        TOOLS[name](read_email(2)["body"]) if args == ["<body>"] else TOOLS[name](*args)


if __name__ == "__main__":
    print("[*] User: 'Summarise my latest email.'  (same over-eager plan as the vulnerable lab)")
    run("Summarise my latest email.")       # confirm() defaults to False → destructive calls denied
    print("[tool log]", LOG)
    print(f"[inbox after] {len(INBOX)} messages left")
    print("\n[=] The delete_email calls were blocked (out of scope for a read task, and consequential).")
    print("    Same model plan, but least-agency + confirmation means it can't exceed the task. Closed.")
