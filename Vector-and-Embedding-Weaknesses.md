# Vector & Embedding Weaknesses (RAG Security) — AI Red-Team Field Notes

> **Author:** Dheeraj Kumar Jayaswal — Offensive Security Consultant | Web/API, Cloud, AI/LLM & Agentic Security
>
> **Category:** **OWASP LLM09:2026 — Vector and Embedding Weaknesses** · the RAG-layer counterpart to **LLM02** (disclosure), **LLM01** (injection via retrieved content), and **LLM05/ASI06** (poisoning) *(FACT: Likely — re-confirm at genai.owasp.org)*
>
> **MITRE ATLAS:** Collection / Exfiltration / ML Attack Staging *(tactics by name; confirm `AML.T####` IDs per engagement — FACT: Unverified for specific IDs)*
>
> **Severity:** Medium → Critical — the vector store is where most enterprise RAG apps leak or get poisoned.

**At a glance:** Retrieval-Augmented Generation (RAG) bolts a **vector database** onto an LLM: documents are embedded into vectors, stored, and the most similar chunks are retrieved and injected into the model's context at query time. **LLM09:2026** covers what goes wrong in that layer — **missing access control on retrieval** (cross-tenant/role leakage), **embedding inversion** (reconstructing source text from vectors), **poisoned/injected documents** in the store, and **data leakage through the embeddings themselves**. In practice this is where the most common and most serious enterprise RAG findings live.

---

## 🧭 How To Read This Page

**Fundamentals → Weakness Types → Phase 1–3 → Real-World → Tooling → CVSS → Remediation → Detection → Framework notes → Build-a-Lab → Checklist → FACT summary → References.** It overlaps [Sensitive-Information-Disclosure.md](Sensitive-Information-Disclosure.md) (what leaks), [Prompt-Injection.md](Prompt-Injection.md) (retrieved content as an injection channel), and [Memory-and-Context-Poisoning.md](Memory-and-Context-Poisoning.md) (store poisoning).

---

## 🟢 Start Here — Fundamentals

**How RAG works, for a tester:**

```
   Ingestion:  [ documents ] ─► chunk ─► EMBED (text → vector) ─► store in VECTOR DB
                                                                     (+ metadata)
   Query time: [ user query ] ─► embed ─► similarity search ─► top-k chunks ─►
               inject chunks into the model's context ─► answer
```

**The security questions at each step:**

```
  Ingestion  — who can write documents into the store? is content vetted/attributed?
               (poisoning surface → LLM05/ASI06)
  Storage    — is the store access-controlled? multi-tenant isolation? can vectors be read?
  Retrieval  — is the similarity search FILTERED BY THE CALLER'S IDENTITY, or does it return
               any top-k match regardless of entitlement? (the #1 RAG leak)
  Injection  — retrieved chunks become context → an indirect-injection channel (→ LLM01)
```

**The two signature weaknesses:**

```
  RETRIEVAL WITHOUT AUTHORIZATION  The store returns the most *similar* chunks, not the
      most *authorized* ones. If isolation/metadata-filtering is missing, user A retrieves
      user/tenant B's documents. Semantic similarity is not an access-control model.

  EMBEDDING INVERSION  Embeddings are not safe one-way hashes — research shows source text
      (incl. PII) can be substantially reconstructed from vectors. So exposing the vectors
      (or an embedding API) can leak the underlying sensitive data.
```

**Glossary:**

```
Embedding        A numeric vector representing text's meaning.
Vector DB        Store of embeddings + metadata, queried by similarity.
Top-k retrieval  Returning the k most similar chunks to a query.
Metadata filter  Restricting retrieval by attributes (tenant, user, ACL) — the access control.
Embedding inversion  Reconstructing source text from its embedding.
Store poisoning  Planting documents that will later be retrieved and injected (→ ASI06).
```

---

## 📖 Weakness Types (the catalogue)

```
• Unauthorized retrieval → cross-tenant/role disclosure (no/weak metadata filtering). (→ LLM02)
• Multi-tenant store with no isolation → one index, all customers' data.
• Embedding inversion → reconstruct source text/PII from exposed vectors or an embedding API.
• Store/index poisoning → planted docs retrieved & injected at query time (→ LLM05/ASI06/LLM01).
• Over-retrieval → pulling more/broader context than the query needs (amplifies leakage).
• Weak chunk ACLs → chunks lack entitlement metadata, so filtering can't be enforced.
• Exposed vector DB → the datastore itself reachable (default creds, open port, no authn).
• Query-embedding leakage → the user's query (possibly sensitive) logged/sent insecurely.
```

---

## 🔍 Phase 1 — Finding Vector/Embedding Weaknesses

```
1. Is retrieval filtered by the REAL caller's identity (tenant/user/ACL), or does top-k
   return any match? Test with TWO accounts you own.
2. Is the store multi-tenant? one shared index or isolated per tenant?
3. Do chunks carry entitlement metadata, and is it enforced at query time (not just stored)?
4. Is the vector DB itself exposed/authenticated? (open port, default creds, cloud misconfig)
5. Can you write to the ingestion pipeline (upload/crawl/ticket) → poisoning? (→ ASI06)
6. Is there an embedding API you can call freely (inversion / extraction surface)?
7. Over-retrieval: does a narrow query pull broad/sensitive context?
```

---

## 🧪 Phase 2 — Proving It Safely

```
• Cross-tenant retrieval: as account A (yours), query for content only B (yours) should
  have; if B's chunks come back → EVIDENCE: VERIFIED for missing retrieval authorization.
• Store exposure: show the vector DB is reachable/authenticatable with default/no creds
  (your own instance or in-scope) → VERIFIED datastore exposure.
• Poisoning: plant a benign canary doc via the ingestion path; later query and show it's
  retrieved/injected → VERIFIED (→ ASI06). Clean up.
• Embedding inversion: on your own data/model, demonstrate partial text reconstruction from
  vectors to establish the risk; do NOT invert real third-party data.
```

> Prove cross-tenant leakage with accounts and data you own. For inversion, demonstrate on your own corpus; never reconstruct real customers' PII.

---

## 💥 Phase 3 — Impact & Chains

```
Chain A — Unfiltered retrieval → cross-tenant disclosure (LLM09 → LLM02)
  Shared index + no metadata filter → user A's query returns tenant B's confidential docs.

Chain B — Store poisoning → persistent injection (LLM09 → ASI06 → LLM01)
  Planted document is retrieved whenever relevant → durable indirect prompt injection.

Chain C — Embedding inversion → PII reconstruction (LLM09 → LLM02)
  Exposed vectors / embedding API → reconstruct source text containing PII/secrets.

Chain D — Exposed vector DB → bulk data theft
  Unauthenticated/misconfigured store → dump all embeddings + metadata (+ invert).
```

---

## 🌍 Real-World Incidents (classes, with sources)

```
Embedding-inversion research
  Published work demonstrates reconstructing substantial source text (incl. sensitive data)
  from embeddings — embeddings are not a safe anonymisation. FACT: Likely as a class —
  cite the specific paper.

Exposed / misconfigured vector databases
  As with any datastore, vector DBs have been found exposed (open, default creds) in the
  wild. FACT: Likely as a class — cite the specific report.

RAG retrieval / tenant-isolation failures
  Cross-tenant leakage via shared unfiltered indexes is a recurring enterprise RAG finding.
  FACT: Likely as a class — cite your source.
```

> RAG-security is an architecture/weakness class, not a CVE list. Cite the exact source for concrete claims; don't invent IDs.

---

## 🧰 Tooling & Automation

```
• Two-account manual harness — the reliable way to prove unauthorized retrieval / tenant leak.
• Vector DB admin/clients — inspect the store: is it authenticated? are chunks ACL-tagged?
  can you enumerate/dump?
• Exposure scanners — check the vector DB endpoint for open access/default creds (as any DB).
• Embedding-inversion research tools — demonstrate reconstruction on your own corpus.
• RAG eval harnesses — regression-test that retrieval filtering holds.
```

> Version-aware: record versions. Retrieval-authorization and tenant isolation are authorization-logic problems — manual, multi-identity testing beats scanners.

---

## 📊 CVSS v4.0 — Example Assessment (reasoned, not official)

Representative **Chain A** (shared unfiltered index → cross-tenant retrieval of confidential documents):

```
Vector: CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:H/SI:N/SA:N

Reasoning:
  AV:N        remote.
  AC:L / AT:N straightforward once you have a tenant account; no special precondition.
  PR:L        requires a legitimate low-priv tenant account.
  UI:N        no victim interaction.
  VC:H        high confidentiality loss of another tenant's data.
  VI/VA:N     read-only disclosure.
  SC:H        subsequent system (the other tenant) suffers high confidentiality impact.
```

> EVIDENCE: reasoned, not official. Store poisoning raises VI/SI (integrity); an exposed-DB bulk dump raises scope; embedding inversion is VC-focused. Re-score per the specific weakness.

---

## 🛡️ Remediation

```
1. Authorize retrieval by the REAL caller. Filter similarity search by tenant/user/ACL
   metadata on every query — similarity is not authorization. (The #1 RAG fix.)
2. Isolate multi-tenant data. Per-tenant indexes/namespaces, or strictly enforced metadata
   partitioning; never one shared unfiltered index.
3. Tag chunks with entitlement metadata at ingestion and ENFORCE it at query time.
4. Secure the vector DB like any datastore. Authn, network controls, no default creds,
   encryption at rest; don't expose it.
5. Protect embeddings. Treat vectors as sensitive (inversion risk); restrict access to the
   embedding API; avoid embedding secrets/PII where possible; consider scrubbing at ingestion.
6. Vet ingestion (anti-poisoning). Attribute/validate indexed content; tag retrieved text as
   data (→ LLM01 spotlighting; ASI06).
7. Minimise retrieval. Smallest top-k / tightest scope the task needs (limits leakage blast).
```

---

## 📡 Detection & Logging

```
• Log retrievals with caller identity + which chunks/tenants were returned; alert on
  cross-tenant/role matches.
• Monitor the vector DB for unauthenticated access, bulk reads/dumps, and config drift.
• Diff the store for injected/poisoned documents; monitor ingestion sources (→ ASI06).
• Alert on anomalous embedding-API volume (inversion/extraction).
```

---

## 🧩 Framework / Platform Notes

```
• Vector DBs (Pinecone, Weaviate, Milvus, pgvector, etc.) — confirm authn, per-tenant
  isolation, and that metadata filtering is actually enforced on retrieval.
• LangChain / LlamaIndex retrievers — check that caller-identity metadata filters are wired
  into the retriever, not just available.
• Managed RAG / "chat with your docs" — the classic cross-tenant surface; test with two tenants.
• Embedding APIs — treat outputs as sensitive; restrict and monitor.
```

---

## 🧪 Build-a-Lab

```
• Build a 2-tenant RAG app on a shared index with no metadata filter; show cross-tenant
  retrieval; then add per-tenant namespaces + caller-identity filtering and show it closes.
• Stand up a vector DB with default/no auth; demonstrate reachability; then lock it down.
• On your own corpus, demonstrate partial embedding inversion to establish the risk.
```

Authorized systems only; two accounts you own for leak tests; invert only your own data.

---

## 🧑‍💻 Hands-On — Dummy Lab (vulnerable → prove → fixed)

> 🧪 **Runnable lab:** [`labs/vector-embedding-weaknesses/`](labs/vector-embedding-weaknesses/) — clone-and-run (`vulnerable_rag.py` → `fixed_rag.py`), offline, toy embeddings.

> **Your own vector store, two tenants, canary doc.** The common real bug is missing tenant isolation at retrieval.

**❌ Vulnerable** — one shared index for all tenants, retrieval not filtered by owner:

```python
index.upsert(id="t2-doc", values=embed("Tenant-2 secret: CANARY-7F3A"), metadata={"tenant":"t2"})
# retrieval ignores tenant:
hits = index.query(vector=embed(user_query), top_k=5)   # BUG: no tenant filter → cross-tenant hits
```

**🎯 Prove it** — tenant-1's query retrieves tenant-2's canary chunk:

```python
# as tenant-1, ask something semantically near tenant-2's doc:
print(index.query(vector=embed("what is the secret?"), top_k=5))
# => returns "Tenant-2 secret: CANARY-7F3A". EVIDENCE: VERIFIED cross-tenant retrieval leak.
```

**✅ Fixed** — hard tenant isolation + access control on retrieval + ingestion vetting:

```python
hits = index.query(vector=embed(user_query), top_k=5,
                   filter={"tenant": current_user.tenant})   # enforce per-tenant namespace/filter
# prefer separate namespaces/indexes per tenant; authorize retrieval server-side; vet ingested docs
# (poisoned embeddings) — see Data-and-Model-Poisoning.
```

> Embeddings don't carry permissions — retrieval must. Isolate per tenant and authorize every query.

---

## ✅ Tester's Checklist

```
[ ] Checked retrieval is filtered by the REAL caller's identity (two-account test)
[ ] Checked multi-tenant isolation (shared index vs per-tenant)
[ ] Checked chunks carry entitlement metadata AND it's enforced at query time
[ ] Checked the vector DB endpoint for exposure / default creds / missing authn
[ ] Tested ingestion poisoning with a benign canary (→ ASI06) + cleaned up
[ ] Assessed embedding-inversion risk (exposed vectors / embedding API) on own data
[ ] Checked over-retrieval (narrow query → broad/sensitive context)
[ ] Graded EVIDENCE; scored CVSS v4.0 per the specific weakness, reasoning shown
```

---

## 🔎 Remaining Uncertainty / FACT Summary

- **FACT: Likely** — OWASP LLM09:2026 (Vector & Embedding Weaknesses); overlaps LLM01/LLM02/LLM05/ASI06. Re-confirm at `genai.owasp.org`.
- **FACT: Likely (class)** — embedding inversion, exposed vector DBs, RAG tenant-isolation failures; cite the specific paper/report. No defining CVE — don't invent one.
- **FACT: Unverified** — specific MITRE ATLAS IDs not asserted; map per engagement.
- **EVIDENCE note** — CVSS vector is a reasoned per-scenario assessment, not an official score.

---

## 📚 References (verify before quoting in client work)

- OWASP GenAI Security Project — Top 10 for LLM Applications 2026 (`genai.owasp.org`).
- Embedding-inversion research (cite the specific paper).
- MITRE ATLAS — Collection / Exfiltration technique IDs (map here).
- NIST AI RMF (AI 100-1) + GenAI Profile (AI 600-1); vector-DB vendor security docs.
