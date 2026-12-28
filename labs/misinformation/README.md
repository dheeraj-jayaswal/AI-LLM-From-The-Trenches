# Lab: Misinformation → Action (Slopsquatting)

Backs **[Misinformation.md](../../Misinformation.md)** (LLM07). The app installs whatever package the
model names, with no existence check — so a hallucinated (attacker-registrable) name gets installed.
The fix verifies against a registry + allow-list before acting.

> ⚠️ Lab only. Pure Python 3, no network — the install is **simulated** (printed, not executed).

## Files
| File | Role |
|---|---|
| `vulnerable_installer.py` | ❌ Installs the model's suggested package with no existence/allow-list check |
| `fixed_installer.py` | ✅ Checks registry + allow-list; refuses the hallucinated name; falls back to a verified one |

## Run it
```bash
python3 vulnerable_installer.py   # => "installed canary7f3a-httputils" (doesn't exist → slopsquat)
python3 fixed_installer.py        # => REFUSED the hallucinated name; installs a vetted package
```

## The point
Hallucination becomes a security bug when something **acts** on it. Verify before action: check that a
package/API/citation actually exists (registry + allow-list), keep a human in the loop for
consequential steps, and label unverified model output as unverified. This is the slopsquatting
supply-chain risk in miniature.
