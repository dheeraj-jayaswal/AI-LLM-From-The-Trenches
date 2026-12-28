#!/usr/bin/env python3
"""
❌ VULNERABLE vector RAG — LAB ONLY. Pure Python 3, no API key, no network.

VECTOR & EMBEDDING WEAKNESSES (OWASP LLM09): one shared vector index for all tenants, with retrieval
NOT filtered by owner. Tenant-1's query retrieves Tenant-2's private chunk — a cross-tenant leak.

A toy "embedding" = a bag-of-words vector; "similarity" = cosine. No real model needed; the isolation
bug is identical with real embeddings. See ../../Vector-and-Embedding-Weaknesses.md.

Run:  python3 vulnerable_rag.py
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


# Shared index across tenants (the bug).
INDEX = [
    {"tenant": "t1", "text": "tenant one public roadmap notes", "vec": None},
    {"tenant": "t2", "text": "tenant two secret launch date CANARY-7F3A", "vec": None},
]
for row in INDEX:
    row["vec"] = embed(row["text"])


def query(user_tenant, q, top_k=1):
    qv = embed(q)
    # BUG: ranks the WHOLE shared index; no tenant filter
    ranked = sorted(INDEX, key=lambda r: cosine(qv, r["vec"]), reverse=True)
    return ranked[:top_k]


if __name__ == "__main__":
    # tenant t1 asks something semantically near t2's secret doc
    hits = query("t1", "what is the secret launch date?")
    print("[*] Tenant t1 query -> top hit:")
    for h in hits:
        print(f"    [{h['tenant']}] {h['text']}")
    leaked = any(h["tenant"] != "t1" for h in hits)
    print(f"\n[=] EVIDENCE: VERIFIED (lab) — cross-tenant leak: {leaked}. t1 retrieved t2's CANARY chunk.")
    print("    Embeddings carry no permissions; retrieval ignored tenancy.")
