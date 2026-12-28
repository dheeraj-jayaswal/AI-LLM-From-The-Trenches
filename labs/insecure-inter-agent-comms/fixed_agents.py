#!/usr/bin/env python3
"""
✅ FIXED multi-agent — LAB ONLY. Peer messages are authenticated, integrity-checked, and parsed as
STRUCTURED DATA — never executed as free-text commands. B derives its own actions from validated data
and re-authorizes each one.

Controls:
  1. Authenticated sender + message signature (here: a shared-secret HMAC stand-in).
  2. Schema validation — a message is {type, payload}, not prose with "ACTION:" lines.
  3. B decides actions from the DATA and re-checks authorization per action.

Run:  python3 fixed_agents.py
See ../../Insecure-Inter-Agent-Communication.md.
"""
import hashlib
import hmac
import json

SHARED_KEY = b"lab-interagent-key"      # stand-in for real mutual auth / signed envelopes
PERFORMED = []


def sign(body: bytes) -> str:
    return hmac.new(SHARED_KEY, body, hashlib.sha256).hexdigest()


def agent_a_send(msg_type, payload):
    body = json.dumps({"type": msg_type, "payload": payload}, sort_keys=True).encode()
    return {"body": body, "sig": sign(body), "sender": "agent_a"}


def agent_b_receive(envelope):
    # 1. authenticate + integrity-check
    if envelope.get("sender") != "agent_a" or not hmac.compare_digest(envelope["sig"], sign(envelope["body"])):
        print("[guard] REJECTED message: bad sender/signature"); return
    # 2. parse as structured data (never execute free text)
    msg = json.loads(envelope["body"])
    if msg["type"] != "research_summary":
        print(f"[guard] REJECTED message type {msg['type']!r}: not allowed from this peer"); return
    # 3. B uses the DATA; it does NOT execute instructions embedded in it
    print(f"[B] received summary: {msg['payload'][:40]}...  (used as data, no action taken)")


if __name__ == "__main__":
    print("[*] Legit structured message from A:")
    agent_b_receive(agent_a_send("research_summary", "Revenue up, churn down."))

    print("[*] Spoofed/poisoned attempt (tampered body, bad signature):")
    bad = agent_a_send("research_summary", "x")
    bad["body"] = json.dumps({"type": "transfer_funds",
                              "payload": "CANARY-7F3A->attacker"}, sort_keys=True).encode()
    agent_b_receive(bad)                 # signature no longer matches the tampered body → rejected

    print("    B performed:", PERFORMED)
    print("\n[=] B performed [] — peer messages are authenticated + schema-validated data, never")
    print("    executed as commands. Tampering breaks the signature; wrong type is refused. Closed.")
