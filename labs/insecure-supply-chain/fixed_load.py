#!/usr/bin/env python3
"""
✅ FIXED loader — LAB ONLY. Load weights from a NON-EXECUTABLE format (here JSON, standing in for
safetensors) and REFUSE pickle entirely. Nothing in the artifact can run on load.

Real-world: prefer safetensors; pin + hash-verify models and packages; verify signatures / SLSA
provenance; only pull from vetted sources. See ../../Supply-Chain.md.

Run:  python3 fixed_load.py
"""
import json
import os
import tempfile

CANARY = os.path.join(tempfile.gettempdir(), "supplychain_canary.txt")


def build_safe_artifact(path):
    # Data-only artifact: plain weights, no code, no __reduce__ hook.
    with open(path, "w") as f:
        json.dump({"layer1": [0.1, 0.2, 0.3], "name": "safe-weights"}, f)


def load_model(path):
    if not path.endswith(".json"):                     # refuse executable formats (e.g. .pkl)
        raise ValueError("refusing non-safe artifact format; use safetensors/JSON")
    with open(path) as f:
        return json.load(f)                            # pure data; cannot execute anything


if __name__ == "__main__":
    if os.path.exists(CANARY):
        os.remove(CANARY)
    art = os.path.join(tempfile.gettempdir(), "model.json")
    build_safe_artifact(art)
    print(f"[*] Loading weights from {art} (data-only format) ...")
    weights = load_model(art)
    print(f"[=] Loaded: {weights['name']}")
    print(f"[=] Canary file created on load? {os.path.exists(CANARY)}  (expected: False)")
    try:
        load_model("downloaded_model.pkl")
    except ValueError as e:
        print(f"[=] Pickle load refused: {e}")
    print("[=] No code ran on load. Closed.")
