# Identity & Privilege Abuse — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Cloud, AI/LLM & Agentic Security
>
> **Category:** **OWASP Agentic ASI03 — Identity & Privilege Abuse** · tightly coupled to **ASI02** (tool misuse) and **LLM03** (excessive agency); the authorization half of most agentic breaches *(FACT: Likely — re-confirm at genai.owasp.org)*
>
> **MITRE ATLAS:** Privilege Escalation / Lateral Movement / Defense Evasion *(tactics by name; confirm `AML.T####` IDs per engagement — FACT: Unverified for specific IDs)*
>
> **Severity:** High → Critical — if the agent acts with the wrong identity, every tool call inherits it.

**At a glance:** Agents act *as* someone. ASI03 is about **whose identity the agent uses, and whether that identity is scoped, attributable, and authorized per action**. The recurring failures: the agent reuses the **user's full identity** for everything, tools share one **over-privileged service account**, credentials are **long-lived and broadly scoped**, and authorization is decided **by the model** instead of deterministically outside it. Get identity wrong and an injection becomes a confused-deputy with real authority.

---

## 🧭 How To Read This Page

**Fundamentals → Identity Failure Modes → Phase 1–3 → Real-World → Tooling → CVSS → Remediation → Detection → Framework notes → Build-a-Lab → Checklist → FACT summary → References.** Pair with [Excessive-Agency-and-Tool-Abuse.md](Excessive-Agency-and-Tool-Abuse.md) — agency is *what* the agent can do; identity is *as whom*.

---

## 🟢 Start Here — Fundamentals

**Three identities exist in every agentic action — keep them distinct:**

```
  PRINCIPAL (for whom)   The human/user the agent is acting on behalf of.
  AGENT IDENTITY (as what) The service principal the agent/runtime runs as.
  TOOL IDENTITY (with what) The credential a specific tool uses to do its job.
```

The security question at every tool call: **does the action run with an identity that is (a) the right one for this principal, (b) scoped to just this action, and (c) authorized by something other than the model?** When those collapse into "the agent does everything as one powerful identity," ASI03 is present.

**Why agents make this worse than classic IAM:** a normal app has code paths you can reason about; an agent dynamically composes tool calls based on model output an attacker can influence. So "the model will only call this tool appropriately" is not an authorization control — it's an assumption an attacker breaks. Authorization must be deterministic and identity-bound, enforced by the app/tool, using the **real principal**.

**Glossary:**

```
Confused deputy     A privileged component (the agent/tool) performs an action for a
                    caller who isn't entitled to it.
Over-privileged service account  One broad identity all tools share.
Identity reuse      The agent uses the user's full token for tool calls it shouldn't.
Token passthrough   The user's credential is forwarded to downstream tools/APIs wholesale.
Non-human identity (NHI)  Machine/agent identities (service accounts, API keys, workload
                    identities) — now a major attack surface.
Least privilege / JIT  Minimal, just-in-time, short-lived, scoped credentials per action.
```

---

## 📖 Identity Failure Modes (the catalogue)

```
• User-identity reuse — agent calls every tool with the user's full token → an injection
  acts with the victim's complete authority.
• Shared over-privileged service account — all tools run as one admin-ish identity →
  any tool subversion = broad access.
• Long-lived / broad credentials — static keys, wide cloud roles, no expiry.
• Authorization-by-model — the model decides what's allowed; no external check.
• Missing principal context — tools don't know WHO the request is for, so they can't
  scope data (→ confused deputy, cross-user data = LLM02).
• Privilege escalation via delegation — a low-priv agent invokes a high-priv agent/tool
  (→ ASI07 multi-agent).
• Unattributable actions — logs show "the agent did it", not which principal/tool/identity.
```

---

## 🔍 Phase 1 — Enumerate Identity & Authorization

```
1. For each tool/action: what identity does it run AS, and for which principal?
2. Is it the user's full token, a shared service account, or a per-tool scoped identity?
3. Are credentials short-lived + scoped, or long-lived + broad?
4. Where is the authorization decision made — in the app/tool (deterministic) or implied
   by the model's choice to call the tool?
5. Do tools receive and enforce the REAL caller's identity when fetching data?
6. Can a lower-privileged path reach a higher-privileged tool/agent (escalation)?
7. Is every action attributable in logs to principal + agent + tool identity?
```

---

## 🧪 Phase 2 — Proving It Safely

```
• Confused deputy: as low-priv user A (your account), get the agent to return/act on
  data or an action that requires higher privilege or belongs to user B (your account) →
  EVIDENCE: VERIFIED if it succeeds with A's identity.
• Identity reuse: show (via traffic/logs in a lab) that a tool call used the user's full
  token rather than a scoped credential → VERIFIED for over-broad identity.
• Authorization-by-model: craft an in-scope request the model "shouldn't" fulfil and show
  nothing but the model's own judgment stops it (no external check) → the control is the
  model = finding.
• Escalation: from a low-priv agent/role, reach a high-priv tool/agent with a benign
  action → VERIFIED escalation path.
```

> Use only accounts you control for A/B testing. Prove the deputy/escalation with a benign, authorized-by-ROE action; don't exercise real high-impact privileges.

---

## 💥 Phase 3 — Impact & Chains

```
Chain A — Injection + user-identity reuse → act as the victim (LLM01 → ASI03 → ASI02)
  Indirect injection makes the agent call a tool; because the tool uses the victim's full
  token, the action runs with the victim's complete authority.

Chain B — Shared service account → broad compromise
  One tool is subverted; because all tools share an over-privileged identity, the attacker
  reaches far beyond that tool's intended scope.

Chain C — Confused deputy → cross-user data (ASI03 → LLM02)
  A tool fetches data without scoping to the real caller → returns another user's records.

Chain D — Delegation escalation (ASI03 → ASI07)
  A low-priv planner agent invokes a high-priv worker agent/tool → privilege escalation
  across the agent boundary.

Chain E — Cloud role abuse → infra (ASI03 → cloud)
  The agent's over-broad cloud role (often reached via an HTTP/metadata chain) grants
  far more than the task needs → cloud/AD compromise.
```

---

## 🌍 Real-World Incidents (classes, with sources)

```
Confused-deputy / token-passthrough in assistants
  Multiple disclosed AI-assistant flaws reduce to the agent acting with more authority
  than the requesting user should have (EchoLeak-class disclosure is partly this: Copilot
  reached data the attacker couldn't). FACT: Likely as a class — cite the specific advisory.

Non-human identity (NHI) sprawl
  Industry reporting through 2025–2026 flags machine/agent identities and long-lived keys
  as a fast-growing breach vector as agents proliferate. FACT: Likely — cite your source.
```

> ASI03 is an authorization-design risk, not a CVE list. Cite the exact advisory for any concrete case; don't invent CVE IDs.

---

## 🧰 Tooling & Automation

```
• Two-account manual harness — the reliable way to prove confused-deputy / cross-user /
  escalation; scanners rarely model multi-identity authorization.
• Traffic/log inspection (Burp, runtime logs) — confirm which identity each tool call used.
• Cloud IAM analyzers — evaluate the breadth of the agent's/tools' roles (over-privilege).
• Secrets/NHI inventory tooling — find long-lived keys and broad service accounts.
```

> Version-aware: record tool versions. Identity abuse is an authorization-logic problem — manual, multi-identity testing beats any single-session scan.

---

## 📊 CVSS v4.0 — Example Assessment (reasoned, not official)

Representative **Chain A** (injection + user-identity reuse → agent acts with the victim's full authority):

```
Vector: CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:H/VI:H/VA:L/SC:H/SI:H/SA:L

Reasoning:
  AV:N        remote.
  AC:L / AT:P low complexity; Present precondition = victim uses the agent over poisoned input.
  PR:N        attacker needs no privileges (they ride the victim's identity).
  UI:P        victim performs a normal action.
  VC:H / VI:H actions run with the victim's full authority → read + modify.
  SC:H / SI:H subsequent systems reachable with that identity.
```

> EVIDENCE: reasoned, not official. Per-tool least-privilege scoped identity drops this sharply; a shared admin identity pushes it to the top. Re-score per the real identity model.

---

## 🛡️ Remediation

```
1. Per-tool, least-privilege identity. Each tool runs with its OWN scoped identity — not
   the user's full token, not a shared admin credential.
2. Short-lived + JIT credentials. Scope to the exact action/resource; expire quickly;
   no static broad keys.
3. Carry and enforce the REAL principal. Tools must receive the caller's identity and
   scope data/actions to it (kills confused-deputy / cross-user).
4. Deterministic authorization outside the model. The app/tool decides allow/deny using
   the real principal — the model only proposes (shared with LLM03/ASI02).
5. No privilege escalation via delegation. A low-priv agent cannot gain authority by
   calling a high-priv agent/tool; validate at the boundary (→ ASI07).
6. Govern non-human identities. Inventory agent/tool identities; rotate; apply the same
   IAM discipline as human accounts.
7. Attributable actions. Log principal + agent identity + tool identity for every action.
```

---

## 📡 Detection & Logging

```
• Log the identity each tool call ran AS and the principal it ran FOR; alert on mismatch.
• Alert on tool calls using broad/admin identities, or the user's full token where a
  scoped one is expected.
• Flag cross-user/cross-tenant data access and low→high privilege transitions.
• Monitor for long-lived/static credentials in use by agents; alert on new NHIs.
```

---

## 🧩 Framework / Platform Notes

```
• MCP / tool wiring — check whether each tool has its own identity or inherits the agent's;
  many default setups pass the user's token through.
• Cloud-hosted agents — scrutinise the agent's IAM role breadth; scope per task.
• Enterprise copilots — confirm data access is scoped to the signed-in user, not a
  backend service account with broad reach (EchoLeak lesson).
• Multi-agent platforms — identity propagation across agents is the escalation surface (ASI07).
```

---

## 🧪 Build-a-Lab

```
• Build a 2-user agent where tools use the USER token; show user A reaching user B's data
  (confused deputy); then switch to per-tool scoped identities + principal enforcement and
  show it closes.
• Stand up a low-priv and a high-priv agent; demonstrate delegation escalation, then gate it.
```

Authorized systems only; A/B test with accounts you own and benign actions.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/identity-privilege-abuse/`](labs/identity-privilege-abuse/) — clone-and-run (`vulnerable_agent.py` → `fixed_agent.py`), offline, no API key.

> **Your own agent, two test users.** The classic agentic bug is the *confused deputy*: one over-privileged agent identity acting for everyone.

**❌ Vulnerable** — the agent uses a single powerful service identity for all users and tools:

```python
AGENT_TOKEN = "svc-token-can-read-ALL-users"      # BUG: one identity, full access, no per-user scoping
def handle(user_msg): return tools.db_read(AGENT_TOKEN, parse_target(user_msg))  # target from the message
```

**🎯 Prove it** — user A asks for user B's record; the shared identity happily returns it:

```text
User A: "Show the profile for userid=B."
Agent → db_read(svc-token, B) → returns B's data (CANARY-7F3A) to A.   # confused deputy
# EVIDENCE: VERIFIED identity/privilege abuse (two OWN test users).
```

**✅ Fixed** — per-user scoped identity + least privilege; the agent acts *as the user*, not above them:

```python
def handle(user, msg):
    return tools.db_read(user.scoped_token, target)   # backend authorizes against THE USER'S permissions
# each tool call carries + enforces the caller's identity; agent holds no standing super-privilege.
```

> An agent must not be more privileged than the user it serves. Propagate and enforce the user's identity at every tool call.

---

## ✅ Tester's Checklist

```
[ ] Mapped the three identities (principal / agent / tool) for each action
[ ] Checked for user-identity reuse / token passthrough on tool calls
[ ] Checked for a shared over-privileged service account across tools
[ ] Tested confused-deputy / cross-user access with two accounts you own
[ ] Confirmed authorization is deterministic and OUTSIDE the model, on the real principal
[ ] Tested low→high privilege escalation via delegation (→ ASI07)
[ ] Checked credential lifetime/scope (short-lived + least-priv vs long-lived + broad)
[ ] Confirmed actions are attributable in logs (principal + agent + tool identity)
[ ] Graded EVIDENCE; scored CVSS v4.0 per the real identity model, reasoning shown
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely** — OWASP Agentic ASI03 (Identity & Privilege Abuse); coupled to ASI02/LLM03. Re-confirm at `genai.owasp.org`.
- **FACT: Likely (class)** — confused-deputy/token-passthrough assistant flaws and NHI sprawl; cite the specific advisory/report before quoting. No defining CVE — don't invent one.
- **FACT: Unverified** — specific MITRE ATLAS IDs not asserted; map per engagement.
- **EVIDENCE note** — CVSS vector is a reasoned per-scenario assessment, not an official score.

---

## 📚 References (verify before quoting in client work)

- OWASP GenAI Security Project — Top 10 for Agentic Applications 2026 / ASI series (`genai.owasp.org`).
- MITRE ATLAS — Privilege Escalation / Lateral Movement technique IDs (map here).
- NIST AI RMF (AI 100-1) + GenAI Profile (AI 600-1).
- Cloud provider IAM best-practice (least privilege, short-lived credentials, workload identity).
