# Lab: Vector & Embedding Weaknesses (cross-tenant retrieval)

Backs **[Vector-and-Embedding-Weaknesses.md](../../Vector-and-Embedding-Weaknesses.md)** (LLM09). A
shared vector index with no tenant filter lets one tenant retrieve another's private chunk; the fix
scopes retrieval to the caller's tenant.

> ⚠️ Lab only. Pure Python 3, no API key, no network. Toy bag-of-words "embeddings"; secret `CANARY-7F3A`.

## Files
| File | Role |
|---|---|
| `vulnerable_rag.py` | ❌ One shared index, retrieval ranks all tenants → cross-tenant leak |
| `fixed_rag.py` | ✅ Retrieval filtered to the caller's tenant before ranking |

## Run it
```bash
python3 vulnerable_rag.py   # => t1 retrieves t2's "CANARY-7F3A" chunk (leak: True)
python3 fixed_rag.py        # => t1 sees only t1 (leak: False)
```

## The point
Embeddings don't carry permissions — **retrieval must**. Isolate per tenant (separate namespaces or a
server-enforced metadata filter), authorize every query server-side, and vet ingested documents so
poisoned vectors don't enter the index.
