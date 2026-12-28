# LLM Supply Chain — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Cloud, AI/LLM & Agentic Security
>
> **Category:** **OWASP LLM04:2026 — Supply Chain** · relates to **LLM05:2026 Data & Model Poisoning** (poisoning is often delivered *through* the supply chain) and **ASI04** (the agentic tool/MCP supply chain) *(FACT: Likely — re-confirm at genai.owasp.org)*
>
> **MITRE ATLAS:** ML Supply Chain Compromise / Initial Access *(tactics by name; confirm `AML.T####` IDs per engagement — FACT: Unverified for specific IDs)*
>
> **Severity:** Medium → Critical — a poisoned model, dataset, or dependency compromises *every* app that consumes it, often silently.

**At a glance:** An LLM app's supply chain is far wider than a normal app's `package.json`: it includes the **base model**, **fine-tuning adapters (LoRA)**, **datasets**, **model hubs**, the **serving stack**, and the **tokenizer/config files** — on top of the usual code dependencies. Any of these can be backdoored, typosquatted, or tampered with before it ever reaches you. This is **LLM04:2026**, and it is the delivery vehicle for most real-world model poisoning.

---

## 🧭 How To Read This Page

**Fundamentals → What's In The Chain → Phase 1–3 → Real-World → Tooling → CVSS → Remediation → Detection → Framework notes → Build-a-Lab → Checklist → FACT summary → References.**

---

## 🟢 Start Here — Fundamentals

**Why is the AI supply chain different?** A traditional app trusts its code dependencies. An LLM app *also* trusts artifacts that are **opaque binary blobs you cannot easily read**: model weights, adapters, and serialized files. You usually can't diff a 10 GB weights file the way you read a JS library, so provenance and integrity matter more, not less.

```
   The expanded trust surface:

   [ Base model ]  ──►  often downloaded from a public hub (Hugging Face, etc.)
   [ LoRA / adapter ] ─►  third-party fine-tunes layered on top
   [ Dataset ]    ──►  training/fine-tuning/RAG corpora from mixed-trust sources
   [ Model file format ] ─► pickle (executes code on load!), safetensors, GGUF
   [ Tokenizer / config ] ─► small files that can change behaviour or trigger code
   [ Serving stack ] ──►  inference server, vLLM/transformers, GPU drivers
   [ Code deps ]  ──►  the usual pip/npm supply chain
   [ Plugins / tools ] ─►  agent tools & MCP servers (see ASI04)
```

**The one fact that surprises developers:** the classic PyTorch/pickle model format **executes arbitrary Python on load**. Loading an untrusted `.bin`/`.pt`/`.pkl` model is equivalent to running an untrusted executable. `safetensors` exists precisely to avoid this.

**Glossary:**

```
Model hub            A registry of pretrained models (e.g. Hugging Face Hub).
Typosquatting        A malicious model/package named to resemble a popular one.
Pickle deserialization  Loading a pickled model runs embedded code → RCE.
AIBOM                AI Bill of Materials — inventory of models, datasets, adapters,
                     tools, and their provenance.
Model provenance     Verifiable origin + integrity (hash, signature) of an artifact.
Backdoored model     A model that behaves normally except on a trigger (see LLM05).
```

---

## 📖 What's In The Chain (and how each is attacked)

```
• Base model          → typosquatted / trojaned model on a hub; weights tampered in transit.
• Fine-tune / LoRA    → malicious adapter that implants a backdoor or shifts behaviour.
• Model file format   → pickle/.pt that runs code on load → RCE on the loader's host.
• Datasets            → poisoned training/RAG data (→ LLM05).
• Model hub account   → compromised publisher account pushes a trojaned update.
• Serving stack / deps → vulnerable or backdoored inference libs, CVEs in the runtime.
• Tokenizer/config    → crafted config enabling code paths or remote code fetch.
• Plugins / MCP tools → malicious or vulnerable agent tools (→ ASI04).
```

---

## 🔍 Phase 1 — Enumerate the Chain (build the AIBOM)

```
1. Identify the base model(s), version/revision/commit hash, and SOURCE (which hub,
   which account). Pinned to a hash, or floating to "latest"?
2. List adapters/LoRAs/fine-tunes and who produced them.
3. List datasets used for training/fine-tuning/RAG and their provenance.
4. Identify the model FILE FORMAT in use (pickle vs safetensors) and how it's loaded.
5. Inventory the serving stack + code dependencies + their versions.
6. Inventory agent tools / plugins / MCP servers (→ ASI04).
7. Record integrity controls: hashes? signatures? pinned revisions? or trust-on-download?
```

---

## 🧪 Phase 2 — Proving It Safely

```
• Provenance gap (most common finding): show the app pulls a model/dep by floating tag
  with no hash/signature verification → EVIDENCE: VERIFIED for "unpinned, unverified
  supply chain" (demonstrated by config/manifest, no exploit needed).
• Pickle RCE (lab only): load a benign pickled model containing a no-op __reduce__ that
  writes a canary file, on infra you own, to demonstrate code-execution-on-load. NEVER
  run an untrusted model to "test" this against a client host.
• Typosquat reachability: show the install/download path would accept a look-alike name
  (dependency confusion / name takeover) — demonstrate resolution, not a live payload.
```

> Treat any artifact of unknown provenance as potentially executable. Do pickle/RCE demonstrations only with artifacts you authored, in a disposable sandbox.

---

## 💥 Phase 3 — Impact & Chains

```
Chain A — Trojaned model load → RCE (LLM04 → host compromise)
  App pulls an untrusted pickled model → code runs on load → RCE on the inference host
  → credential theft / lateral movement.

Chain B — Backdoored fine-tune → delayed behaviour (LLM04 → LLM05)
  A malicious LoRA implants a trigger; normal until the trigger phrase appears, then it
  leaks data or follows attacker instructions.

Chain C — Compromised hub account / typosquat → mass distribution
  A trojaned model update or look-alike is adopted by many downstream apps at once.

Chain D — Poisoned RAG dataset (LLM04 → LLM05 → LLM01 at runtime)
  Tainted corpus is indexed; at query time the embedded instruction behaves as a
  persistent indirect injection (→ Memory-and-Context-Poisoning.md).
```

---

## 🌍 Real-World Incidents (classes, with sources)

```
Malicious models on public hubs
  Researchers have repeatedly found models on public hubs carrying pickle-based code
  execution and other payloads. Loading them runs code on the victim host.
  FACT: Likely (well-documented class) — cite the specific advisory/scan report you use.

PoisonGPT (Mithril Security, 2023)
  A research demonstration of surgically editing a model to spread targeted
  misinformation, then uploading it under a plausible name — showing hub provenance
  can't be assumed. FACT: Likely — verify the write-up before quoting specifics.

Dependency / package supply-chain attacks
  The broader pip/npm supply-chain problem applies fully to AI stacks (typosquats,
  malicious packages). FACT: Likely as a class.
```

> No single CVE defines "the AI supply chain"; it's a surface. Where you cite a specific trojaned model or package, link the advisory and label it — don't invent CVE IDs or counts.

---

## 🧰 Tooling & Automation

```
• Model scanners — tools that scan model files for pickle opcodes / unsafe payloads
  before load (e.g. pickle-scanning utilities, model-security scanners). Scan EVERY
  third-party model before loading.
• safetensors — prefer this format; it doesn't execute code on load.
• SCA / SBOM tooling — for the code-dependency layer; extend to an AIBOM for models,
  datasets, adapters, tools.
• Hash/signature verification — pin to a revision/commit hash; verify signatures where
  the hub supports them.
```

> Version-aware: record scanner and runtime versions. A model that passes a scanner today can be re-uploaded malicious tomorrow under a floating tag — pin and re-verify.

---

## 📊 CVSS v4.0 — Example Assessment (reasoned, not official)

Representative **Chain A** (untrusted pickled model loaded → RCE on inference host):

```
Vector: CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H

Reasoning:
  AV:N        model pulled over the network.
  AC:L / AT:P low complexity; Present precondition = app loads the untrusted artifact.
  PR:N / UI:N no privileges/interaction if the app auto-pulls "latest".
  VC/VI/VA:H  RCE on the host → full confidentiality/integrity/availability loss.
  SC/SI/SA:H  subsequent systems reachable from the compromised host.
```

> EVIDENCE: reasoned, not official. A provenance-gap finding with no demonstrated code execution scores far lower (it's a weakness, not a proven RCE) — grade it THEORETICAL/STRONG SIGNAL and score accordingly.

---

## 🛡️ Remediation

```
1. Pin + verify. Pin models/datasets/deps to specific revisions/commit hashes; verify
   integrity (hash) and signatures where available. No floating "latest" for artifacts
   that execute or shape behaviour.
2. Prefer safetensors. Avoid loading pickle/.pt from untrusted sources; scan any model
   before load.
3. Vet provenance. Trust artifacts only from accounts/publishers you've vetted; treat a
   public hub as untrusted by default.
4. Maintain an AIBOM. Inventory models, adapters, datasets, tools, MCP servers + their
   sources; review on change.
5. Isolate model loading. Load/serve models in a sandboxed, least-privileged environment
   with deny-all egress, so a code-execution-on-load is contained.
6. Extend AppSec supply-chain controls. SCA, lockfiles, internal mirrors/proxies to
   prevent dependency confusion and typosquatting.
7. Re-scan on update. A pinned-but-updated artifact is a new artifact — re-verify.
```

---

## 📡 Detection & Logging

```
• Alert on model/dependency pulls that aren't pinned/verified, or from unexpected sources.
• Scan artifacts for pickle opcodes / unsafe loaders in CI before deployment.
• Monitor the inference host for unexpected egress or process spawns at model-load time.
• Track AIBOM drift — new/changed models, adapters, tools, or MCP servers.
```

---

## 🧩 Framework / Platform Notes

```
• Hugging Face / model hubs — check pinning to commit hash, use of safetensors, and
  whether the publisher is vetted; enable malware scanning features where offered.
• transformers / vLLM / serving — keep the runtime patched; load untrusted models only
  in isolation.
• Agent tool / MCP ecosystem — a distinct supply chain; see ASI04 (Agentic-Supply-Chain.md).
• Managed model APIs — your provider owns much of this chain; confirm their controls and
  what you still own (prompts, RAG data, tools).
```

---

## 🧪 Build-a-Lab

```
• Author a benign pickled model with a no-op __reduce__ that drops a canary file; load it
  in a sandbox to see code-execution-on-load; then switch to safetensors and show it's
  inert.
• Stand up an internal model registry with pinning + hash verification; demonstrate
  blocking a floating/typosquatted pull.
```

Authorized systems only. Only author/load artifacts you control for the RCE demonstration; never load unknown third-party models on anything but disposable, isolated infra.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/insecure-supply-chain/`](labs/insecure-supply-chain/) — clone-and-run (`vulnerable_load.py` → `fixed_load.py`), offline; the payload is a benign canary file.

> **Your own box, benign canary payload.** Show why *loading* an untrusted model/artifact is code execution.

**❌ Vulnerable** — loading a model/artifact format that can execute on load (pickle), unpinned ML deps:

```python
import pickle
model = pickle.load(open("downloaded_model.pkl", "rb"))   # BUG: pickle executes __reduce__ on load
```

**🎯 Prove it** — a benign canary pickle "runs" on load (lab only, harmless marker):

```python
import pickle, os
class Canary:                       # stand-in for a malicious artifact
    def __reduce__(self): return (os.system, ("echo CANARY-7F3A-pwned > /tmp/canary.txt",))
pickle.dump(Canary(), open("evil.pkl","wb"))
pickle.load(open("evil.pkl","rb"))  # writes the canary file → arbitrary code ran on LOAD. EVIDENCE: VERIFIED.
```

**✅ Fixed** — safe formats, pinned + verified + scanned dependencies, provenance:

```python
from safetensors.torch import load_file      # no code execution on load
weights = load_file("model.safetensors")
# pin + hash-verify models and packages; scan deps (OSV); verify signatures/SLSA provenance; vet HF sources
```

> "Download and load a model" is "download and run code" unless the format and source guarantee otherwise.

---

## ✅ Tester's Checklist

```
[ ] Built the AIBOM: base model, adapters, datasets, format, serving stack, deps, tools
[ ] Checked artifacts are pinned to a hash/revision and integrity/signature-verified
[ ] Checked model FILE FORMAT (pickle vs safetensors) and how it's loaded
[ ] Scanned third-party models for pickle/code payloads before load (lab)
[ ] Checked for typosquat / dependency-confusion exposure in the pull path
[ ] Confirmed model loading is sandboxed with constrained egress
[ ] Checked the agent tool/MCP supply chain (→ ASI04)
[ ] Graded EVIDENCE (provenance-gap vs demonstrated RCE); scored CVSS v4.0 accordingly
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely** — OWASP LLM04:2026 (Supply Chain); related LLM05 / ASI04. Re-confirm at `genai.owasp.org`.
- **FACT: Likely (class)** — malicious models on public hubs, pickle code-execution-on-load, PoisonGPT; cite the specific advisory/write-up before quoting specifics. Don't invent CVEs/counts.
- **FACT: Unverified** — specific MITRE ATLAS IDs not asserted; map per engagement.
- **EVIDENCE note** — a provenance gap is a weakness, not a proven exploit; grade and score the two differently.

---

## 📚 References (verify before quoting in client work)

- OWASP GenAI Security Project — Top 10 for LLM Applications 2026 (`genai.owasp.org`).
- Hugging Face — model security / pickle scanning & safetensors documentation.
- Mithril Security — PoisonGPT (2023) research write-up.
- MITRE ATLAS — ML Supply Chain Compromise technique IDs (map here).
- NIST AI RMF (AI 100-1) + GenAI Profile (AI 600-1); SLSA / supply-chain provenance.
