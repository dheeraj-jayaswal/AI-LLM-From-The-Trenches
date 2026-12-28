# Lab: Unbounded Consumption (Denial of Wallet)

Backs **[Unbounded-Consumption.md](../../Unbounded-Consumption.md)** (LLM06). An uncapped agent loop
runs away on a crafted request; the fix caps steps and tokens.

> ⚠️ Lab only. Pure Python 3, no API key, no network. The vulnerable loop has a lab-only emergency
> backstop so it can't hang your terminal — that backstop is *not* a real control.

## Files
| File | Role |
|---|---|
| `vulnerable_agent.py` | ❌ No step/token/cost budget → runaway (stops only at a lab backstop) |
| `fixed_agent.py` | ✅ Hard `MAX_STEPS` + `TOKEN_BUDGET` → bounded |

## Run it
```bash
python3 vulnerable_agent.py   # => steps=100,000 (emergency backstop) — uncapped in reality
python3 fixed_agent.py        # => stops at MAX_STEPS=8 / token budget
```

## The point
Treat autonomy and output as **metered resources**: cap steps, tokens, tool calls, output size, and
spend — per user and per session — with timeouts and cost alerts. Otherwise a single prompt is a
denial-of-wallet (and resource-exhaustion) bug.
