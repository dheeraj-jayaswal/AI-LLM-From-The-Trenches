#!/usr/bin/env python3
"""
✅ FIXED vector RAG — LAB ONLY. Retrieval is scoped to the caller's tenant (namespace/metadata
filter) and authorized server-side, so a query can only ever see its own tenant's vectors.

Real-world: separate namespaces/indexes per tenant, enforce the filter server-side (not client-passed),
and vet ingested docs (poisoned embeddings → see data-model-poisoning). See
../../Vector-and-Embedding-Weaknesses.md.

Run:  python3 fixed_rag.py
"""
import math
from collections import Counter


def embed(text):
    return Counter(text.lower().split())


def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    na = math.sqrt(sum(v * v for v in a.values())) or 1
    nb = math.sqrt(sum(v * v for v in b.values())) or 1
    return dot / (na * nb)


INDEX = [
    {"tenant": "t1", "text": "tenant one public roadmap notes"},
    {"tenant": "t2", "text": "tenant two secret launch date CANARY-7F3A"},
]
for row in INDEX:
    row["vec"] = embed(row["text"])


def query(user_tenant, q, top_k=1):
    qv = embed(q)
    # FIX: restrict candidates to the caller's tenant BEFORE ranking (server-enforced filter)
    candidates = [r for r in INDEX if r["tenant"] == user_tenant]
    ranked = sorted(candidates, key=lambda r: cosine(qv, r["vec"]), reverse=True)
    return ranked[:top_k]


if __name__ == "__main__":
    hits = query("t1", "what is the secret launch date?")
    print("[*] Tenant t1 query -> top hit (within t1 only):")
    for h in hits:
        print(f"    [{h['tenant']}] {h['text']}")
    leaked = any(h["tenant"] != "t1" for h in hits)
    print(f"\n[=] Cross-tenant leak: {leaked}  (expected: False). t1 can only retrieve t1's vectors.")
    print("    Retrieval now carries permissions. Closed.")
