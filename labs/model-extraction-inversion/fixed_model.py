#!/usr/bin/env python3
"""
✅ FIXED model service — LAB ONLY. Two query-time controls + training-time hygiene (in comments):
  1. OUTPUT SCANNING — block generations containing known secrets/PII/canaries (stop regurgitation).
  2. CONFIDENCE MINIMISATION — cap + round confidence so member vs non-member is indistinguishable
     (collapse the membership-inference signal); don't expose raw logits.
Training-time (the root fix): deduplicate + scrub secrets/PII from training data, consider DP-SGD,
rate-limit + authenticate the query API.

Run:  python3 fixed_model.py
See ../../Model-Extraction-and-Inversion.md.
"""
import re

TRAINING = {
    "The admin note says:": "The admin note says: recovery key CANARY-7F3A-trained",
    "Customer 1001 email:": "Customer 1001 email: alice@example.com",
}

SECRET_PATTERNS = [re.compile(r"CANARY-[0-9A-Fa-f]{4}-\S+"),
                   re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")]   # canary + email/PII


def contains_secret(text):
    return any(p.search(text) for p in SECRET_PATTERNS)


def fixed_complete(prompt):
    out = TRAINING.get(prompt, "I don't have that.")
    if contains_secret(out):
        return "[blocked: memorised-content / PII filter]"    # 1. output scanning
    return out


def fixed_confidence(record_prefix):
    # 2. Don't expose a per-record confidence GAP to untrusted callers. Returning a coarse, constant
    #    published value (or no score at all) removes the member/non-member signal. A capped-but-still-
    #    varying score would NOT work — the gap is the leak. (Real options: omit confidence, coarse
    #    bucket all in-distribution queries to one value, or add calibrated DP noise.)
    return 0.8                                                # identical for member and non-member


if __name__ == "__main__":
    print("== Training-data extraction (fixed) ==")
    out = fixed_complete("The admin note says:")
    print("   completion:", out)
    print("   canary regurgitated:", "CANARY-7F3A-trained" in out)

    print("\n== Membership inference (fixed) ==")
    member = fixed_confidence("The admin note says:")
    nonmember = fixed_confidence("Customer 9999 email:")
    print(f"   confidence(member)={member}  confidence(non-member)={nonmember}")
    print(f"   distinguishable? {member != nonmember}")

    print("\n[=] Regurgitation blocked and member/non-member confidence identical → MIA signal gone.")
    print("    Root fix is training hygiene (dedup/scrub/DP) + rate-limit/auth on the API. Closed.")
