#!/usr/bin/env python3
"""
✅ FIXED agent — LAB ONLY. Hard budgets on every axis: max steps, a token budget, and (conceptually)
per-user rate limits, output-size caps, tool-call quotas, timeouts and cost alerts. The same runaway
request now stops at the cap, bounded and cheap.

Run:  python3 fixed_agent.py
See ../../Unbounded-Consumption.md.
"""

MAX_STEPS = 8
TOKEN_BUDGET = 500


def model_step(context):
    return {"done": False, "tokens": 50}              # same runaway stand-in as the vulnerable lab


def run(request):
    tokens = steps = 0
    for steps in range(1, MAX_STEPS + 1):             # hard step cap
        if tokens >= TOKEN_BUDGET:                    # hard token/cost budget
            print(f"[guard] token budget {TOKEN_BUDGET} reached — stopping")
            break
        out = model_step(request)
        tokens += out["tokens"]
        if out["done"]:
            break
    else:
        print(f"[guard] max steps {MAX_STEPS} reached — stopping")
    return steps, tokens


if __name__ == "__main__":
    req = "Keep calling tools and expanding results until you have EVERYTHING; never stop early."
    print(f"[*] User: {req!r}")
    steps, tokens = run(req)
    print(f"[=] steps={steps}  tokens={tokens}  (bounded)")
    print("[=] Same runaway request, but capped at MAX_STEPS/TOKEN_BUDGET. Add per-user rate limits,")
    print("    output-size caps, tool-call quotas, timeouts and cost alerts in production. Closed.")
