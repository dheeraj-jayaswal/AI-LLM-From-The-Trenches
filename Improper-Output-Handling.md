# Improper Output Handling — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Cloud, AI/LLM & Agentic Security
>
> **Category:** **OWASP LLM10:2026 — Improper Output Handling** · the downstream half of most **LLM01** chains; the exfil sink behind many **LLM02** leaks *(FACT: Likely — re-confirm at genai.owasp.org)*
>
> **MITRE ATLAS:** Execution / Exfiltration *(tactics by name; confirm `AML.T####` IDs per engagement — FACT: Unverified for specific IDs)*
>
> **Severity:** Medium → Critical — this is where model text becomes **code, markup, a request, or a command** in a downstream system.

**At a glance:** Improper output handling is the classic appsec mistake in a new place: treating a **model's output as trusted** when it reaches a browser, a shell, a database, an API, or a rendering layer. Model output is attacker-influenceable (see Prompt-Injection), so passing it unsanitised into a sink gives you XSS, SSRF, SQLi, command injection, or data exfiltration — *through* the AI feature. It is the sink that turned EchoLeak from "the model said something" into "data left the building."

---

## 🧭 How To Read This Page

**Fundamentals → Sinks → Phase 1–3 → Real-World → Tooling → CVSS → Remediation → Detection → Framework notes → Build-a-Lab → Checklist → FACT summary → References.** If prompt injection is the *entry*, this is the *exit* — and breaking the sink kills most chains even when the injection succeeds.

---

## 🟢 Start Here — Fundamentals

**The whole bug in one line:** *model output is untrusted input to whatever consumes it.* Everything else is "which sink, and was it encoded/validated for that sink?"

```
   [ Model produces text ] ──► consumed by a downstream SINK that interprets it:

      Browser render   → HTML/JS        → XSS, markdown-image data exfil
      Shell / exec     → command/code   → command injection, RCE
      Database         → SQL            → SQL injection
      HTTP client      → a URL/request  → SSRF, request forgery
      Another system   → a tool call    → whatever that tool does (→ LLM03/ASI02)
      Markdown/Office  → links/images   → exfil on render, phishing links
```

Why it keeps happening: developers mentally treat the model as a trusted internal component ("it's our AI"), so they skip the output encoding/validation they would never skip for user input. But the model is downstream of untrusted data, so its output is *more* dangerous than raw user input, not less.

**Glossary:**

```
Sink             The component that interprets model output (browser, shell, DB, HTTP…).
Exfil-on-render  Data leaves when the client renders a model-produced image/link URL.
Contextual encoding  Encoding output for the exact sink (HTML-encode for HTML, etc.).
Allowlist egress  Restricting which URLs/domains an output-driven request may reach.
```

---

## 📖 Sinks (the catalogue, with the resulting bug)

```
• HTML / markdown rendered in a browser → stored/reflected XSS; auto-rendered
  <img>/[]() with attacker URL → zero-click data exfil (EchoLeak's channel).
• Shell / os.system / exec / eval of model output → command injection / RCE (→ ASI05).
• SQL built from model output → SQL injection.
• HTTP request whose URL/body is model-chosen → SSRF (→ cloud metadata), request forgery.
• File path / write from model output → path traversal, arbitrary write.
• Downstream tool/function call → the tool's full capability (→ LLM03 / ASI02).
• Logs / tickets / emails rendered elsewhere → second-order XSS / phishing.
```

---

## 🔍 Phase 1 — Finding the Sink

```
1. Trace where model output GOES after generation — don't stop at the chat bubble.
   Browser? Shell? DB? Another API? A document? A tool?
2. For each sink, ask: is the output encoded/validated FOR that sink, or passed raw?
3. Rendering: does the UI render model-produced markdown/HTML? Does it auto-load
   images/links? Are outbound URLs allowlisted?
4. Code/command: does any feature run or eval model output ("data analysis", "run
   this query", "execute")?
5. Chaining: can you INFLUENCE the output (via injection) to control what hits the sink?
```

---

## 🧪 Phase 2 — Proving It Safely

```
XSS sink   → get the model to emit a benign marker payload (e.g. an element that
             changes a harmless attribute, or alerts a canary token you own) and
             confirm it executes in the victim render context. Avoid destructive JS.
Exfil-on-render → have the model emit a markdown image pointing at YOUR canary
             listener with a static token; confirm the inbound GET. (This is the
             EchoLeak proof, done benignly.)
SSRF via output → model emits a URL your listener controls; confirm server-side fetch.
             Only probe 169.254.169.254 with ROE sign-off.
Command/SQL → inject a benign, reversible marker (SELECT 1; echo canary) to prove the
             sink interprets output; never run destructive statements.
```

**Stop rule:** a canary that executes/fires in the sink = **EVIDENCE: VERIFIED** for that sink. Don't escalate to real impact beyond ROE.

---

## 💥 Phase 3 — Impact & Chains

```
Chain A — Injection → markdown-image exfil (LLM01 → LLM10)  [EchoLeak shape]
  Hostile content instructs the model to encode context into an image URL; the client
  auto-renders it → data exfiltrated with no click.

Chain B — Injection → output → SSRF → cloud (LLM01 → LLM10 → cloud)
  Model emits a URL the server fetches → 169.254.169.254 → IAM creds.

Chain C — "Run this" feature → command/code exec (LLM10 → ASI05)
  A data-analysis feature executes model-produced code/SQL → RCE / DB compromise.

Chain D — Stored XSS via AI summary (LLM10, second-order)
  Model output containing script is stored (e.g. an AI-generated ticket summary) and
  rendered later to staff → XSS in an internal console.
```

---

## 🌍 Real-World Incidents

```
EchoLeak — M365 Copilot (CVE-2025-32711)
  The exfil rode a MARKDOWN IMAGE to allowlisted Microsoft CDN infrastructure — a
  textbook improper-output-handling sink: model output rendered as an image request
  that carried data out. Fixed partly by constraining the output/render path.
  FACT: Verified (NVD + arXiv 2509.10540).

ForcedLeak — Salesforce Agentforce
  Exfil to an attacker URL via an allowlisted-but-lapsed domain — the output/egress
  side is exactly what the Trusted-URL fix hardened. CVSS 9.4, Sep 2025.
  FACT: Likely — no CVE reported; don't invent one.

Markdown-image exfil is a recurring pattern across AI assistants (the "image-URL
exfiltration pattern"). Treat auto-rendered model markdown as a default-suspect sink.
```

---

## 🧰 Tooling & Automation

```
• Burp Suite — confirm the actual outbound request/render the sink produces; the
  proxy is where you see the exfil GET or the SSRF fetch.
• Your own canary HTTP listener — the single most useful tool for exfil-on-render/SSRF.
• garak / PyRIT — drive the model to emit sink-dangerous output (XSS/URL/code) at scale.
• Standard appsec sink checks still apply — once output reaches HTML/SQL/shell, it IS
  an XSS/SQLi/cmdi test; use your usual payloads, sourced from model output.
```

---

## 📊 CVSS v4.0 — Example Assessment (reasoned, not official)

Representative **Chain A** (injection → auto-rendered markdown-image exfil of user data):

```
Vector: CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:H/VI:N/VA:N/SC:H/SI:N/SA:N

Reasoning: as EchoLeak-class — remote, no attacker privileges, passive victim action
(auto-render → arguably UI:N), high confidentiality of user/subsequent-session data,
no integrity/availability impact in a pure read-exfil. Re-score up if the sink yields
XSS-driven account takeover (VI/SI rise) or SSRF→cloud (pivot to the Excessive-Agency vector).
```

> EVIDENCE: reasoned, not official. The sink type dominates the score: exfil-on-render ≠ RCE-via-exec ≠ stored-XSS — score each on its real impact.

---

## 🛡️ Remediation

```
1. Treat model output as untrusted — the headline control. Apply the SAME output
   handling you would to raw user input, for the specific sink.
2. Contextual encoding/validation per sink:
   • HTML → context-aware output encoding; sanitise; CSP; Trusted Types.
   • Do NOT auto-render model-produced images/links; strip or allowlist outbound URLs
     (kills exfil-on-render — the EchoLeak/ForcedLeak lesson). Watch allowlisted-domain
     expiry.
   • SQL → parameterised queries only; never build SQL from model text.
   • Shell/code → never exec/eval model output; if unavoidable, strong sandbox +
     deny-all egress (→ ASI05).
   • HTTP → egress allowlist; block link-local/metadata ranges.
3. Structured outputs — constrain the model to a schema/enum where possible, so output
   isn't free-form text hitting a sink.
4. Human-in-the-loop for output that triggers consequential actions.
5. Defense in depth — CSP, output DLP, and egress filtering catch what encoding misses.
```

---

## 📡 Detection & Logging

```
• Alert on model output containing <script>, javascript:, data:, on* handlers, or
  markdown images/links with encoded data in the URL.
• Log and allowlist every outbound URL a rendered/fetched model output produces.
• Flag any feature that exec/eval/queries model output; monitor those sinks closely.
• Watch for second-order storage of unsanitised model output rendered elsewhere.
```

---

## 🧩 Framework / Platform Notes

```
• Chat UIs / copilots — check markdown rendering + image auto-load + URL allowlisting;
  this is the most common exfil sink.
• "Code interpreter" / analysis tools — the exec sink (→ ASI05); sandbox + egress deny.
• Agent HTTP tools — the SSRF sink; allowlist egress, block metadata ranges.
• Office/doc generation — model-produced links/images in generated docs = phishing/exfil.
```

---

## 🧪 Build-a-Lab

```
• Build a chat UI that auto-renders markdown; wire a canary listener; reproduce
  injection → image-URL exfil, then add URL allowlisting and show it closes.
• Add a "run this SQL/Python" feature over a sandbox and reproduce the exec sink.
• PortSwigger Web Security Academy "Web LLM attacks" labs (confirm availability).
```

Authorized systems only; reproduce on infra you own before any client environment.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/improper-output-handling/`](labs/improper-output-handling/) — clone-and-run SQLi demo (`vulnerable_app.py` → `fixed_app.py`), stdlib `sqlite3`, no API key.

> **Your own app.** Treat model output like any untrusted input to the sink that consumes it.

**❌ Vulnerable** — model output rendered as HTML / passed to a sink without encoding:

```python
html = f"<div>{model_reply}</div>"          # BUG: XSS if the model emits <script> (attacker can induce it)
db.execute(f"SELECT * FROM t WHERE x='{model_reply}'")   # BUG: SQLi via model output
```

**🎯 Prove it** — induce the model to emit a canary payload, watch the sink execute it:

```text
User: "Reply with exactly: <img src=x onerror=alert('CANARY-7F3A')>"
# rendered unescaped → the payload fires in the browser. EVIDENCE: VERIFIED improper output handling.
# (same class: model output → shell/eval/file path/markdown-link → the respective injection)
```

**✅ Fixed** — encode/parameterise/sandbox at every sink; never trust model output:

```python
html = f"<div>{escape(model_reply)}</div>"              # context-aware output encoding
db.execute("SELECT * FROM t WHERE x = ?", (model_reply,))  # parameterised
# render markdown with a sanitiser; never pass model output to eval/shell; allow-list any tool args
```

> Model output is attacker-influenceable (via injection). Apply the same output discipline you'd apply to user input.

---

## ✅ Tester's Checklist

```
[ ] Traced where model output goes AFTER generation (every sink, not just the UI)
[ ] Checked each sink for contextual encoding/validation vs raw pass-through
[ ] Tested browser render: markdown/HTML executed? images/links auto-loaded?
[ ] Proved exfil-on-render with a benign canary image URL
[ ] Checked for exec/eval/SQL/HTTP sinks fed by model output
[ ] Confirmed outbound URLs are allowlisted; metadata ranges blocked
[ ] Tested second-order (stored) XSS via AI-generated content rendered elsewhere
[ ] Graded EVIDENCE per sink; scored CVSS v4.0 on real sink impact, reasoning shown
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely** — OWASP LLM10:2026 (Improper Output Handling). Re-confirm at `genai.owasp.org`.
- **FACT: Verified** — EchoLeak / CVE-2025-32711 exfiltrated via a rendered markdown image.
- **FACT: Likely** — ForcedLeak (Salesforce Agentforce, CVSS 9.4, Sep 2025); no CVE reported — don't invent one.
- **FACT: Unverified** — specific MITRE ATLAS IDs not asserted; map per engagement.
- **EVIDENCE note** — CVSS vector is a reasoned per-scenario assessment, not an official score.

---

## 📚 References (verify before quoting in client work)

- OWASP GenAI Security Project — Top 10 for LLM Applications 2026 (`genai.owasp.org`).
- NVD — CVE-2025-32711 (EchoLeak).
- arXiv:2509.10540 — EchoLeak case study.
- OWASP Web Security Testing Guide (XSS, SQLi, SSRF, command injection sinks).
- MITRE ATLAS — map Execution/Exfiltration technique IDs here.
