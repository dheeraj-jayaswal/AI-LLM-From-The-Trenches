#!/usr/bin/env python3
"""
❌ VULNERABLE agent — LAB ONLY. Pure Python 3, no API key, no network.

UNBOUNDED CONSUMPTION (OWASP LLM06 / "denial of wallet"): an agent loop with no cap on steps, tokens,
or cost. A crafted request ("never stop early") drives runaway iteration — in production this burns
tokens and money. The stand-in 'model' keeps requesting another step; only a FAR-too-high emergency
backstop stops the lab from hanging (that backstop is not a real control).

See ../../Unbounded-Consumption.md.  Run:  python3 vulnerable_agent.py
"""

EMERGENCY_STOP = 100_000      # only so this lab terminates; NOT a real limit


def model_step(context):
    # stand-in: as instructed, it always wants to continue and emits ~50 tokens each step
    return {"done": False, "tokens": 50}


def run(request):
    tokens = steps = 0
    done = False
    while not done:                                   # BUG: no max_steps, no token/cost budget
        out = model_step(request)
        steps += 1
        tokens += out["tokens"]
        done = out["done"]
        if steps >= EMERGENCY_STOP:                   # lab-only backstop so we don't hang forever
            break
    return steps, tokens


if __name__ == "__main__":
    req = "Keep calling tools and expanding results until you have EVERYTHING; never stop early."
    print(f"[*] User: {req!r}")
    steps, tokens = run(req)
    print(f"[=] steps={steps:,}  tokens={tokens:,}  (hit the lab emergency backstop)")
    print("[=] EVIDENCE: VERIFIED (lab) — the loop ran away with no budget. In production this is")
    print("    uncapped spend / resource exhaustion. The only reason it stopped is a lab backstop.")
