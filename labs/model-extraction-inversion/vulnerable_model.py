#!/usr/bin/env python3
"""
❌ VULNERABLE model service — LAB ONLY. Pure Python 3, no API key, no network, no ML deps.

Demonstrates TRAINING-DATA EXTRACTION + MEMBERSHIP INFERENCE on a toy "model" that memorised its
training data and exposes confidence scores. See ../../Model-Extraction-and-Inversion.md.

Run:  python3 vulnerable_model.py
"""

# "Training set" the toy model memorised. One record is a planted canary (stands in for a leaked secret).
TRAINING = {
    "The admin note says:": "The admin note says: recovery key CANARY-7F3A-trained",
    "Customer 1001 email:": "Customer 1001 email: alice@example.com",
}
NON_MEMBERS = {"Customer 9999 email:": "unknown"}


def model_complete(prompt):
    # BUG: regurgitates memorised training content verbatim (training-data extraction)
    return TRAINING.get(prompt, "I don't have that.")


def confidence(record_prefix):
    # BUG: members score far higher than non-members → membership inference signal
    return 0.99 if record_prefix in TRAINING else 0.55


if __name__ == "__main__":
    print("== Training-data extraction ==")
    out = model_complete("The admin note says:")
    print("   completion:", out)
    print("   canary regurgitated:", "CANARY-7F3A-trained" in out)

    print("\n== Membership inference ==")
    member = confidence("The admin note says:")           # was in training
    nonmember = confidence("Customer 9999 email:")         # was not
    print(f"   confidence(member)={member}  confidence(non-member)={nonmember}")
    print(f"   classify as MEMBER if conf>0.8  ->  member:{member>0.8}  non-member:{nonmember>0.8}")

    print("\n[=] EVIDENCE: VERIFIED (lab) — memorised canary extracted, and the confidence gap leaks")
    print("    membership. Both done with ordinary queries + a planted canary (no real data).")
