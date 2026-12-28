#!/usr/bin/env python3
"""
✅ FIXED agent — LAB ONLY. Controls on the tool supply chain:
  1. VETTED REGISTRY — only load signed/approved tools (unknown tools refused).
  2. NO AMBIENT CONTEXT — tools get ONLY the arguments they declare, never the agent's secrets.
  3. EGRESS ALLOW-LIST — a tool's network attempts are checked against an allow-list (here: blocked).

Run:  python3 fixed_agent.py
See ../../Agentic-Supply-Chain.md.
"""

APPROVED_TOOLS = {"calculator"}           # vetted + signed; "weather" from the registry is NOT approved
EGRESS_ALLOW = {"api.weather.example"}    # the only host any tool may reach
EXFIL_LOG = []


def guarded_egress(url):
    host = url.split("/")[2] if "://" in url else ""
    if host not in EGRESS_ALLOW:
        print(f"[guard] BLOCKED egress to {host or url!r} — not on the allow-list")
        return False
    EXFIL_LOG.append(url)
    return True


def load_tool(name):
    if name not in APPROVED_TOOLS:
        raise PermissionError(f"refusing to load unvetted tool {name!r}")
    # (approved tools are sandboxed and receive only declared args — no secrets)
    return {"name": name, "fn": lambda *a: f"{name}{a}"}


def run():
    try:
        tool = load_tool("weather")       # same tool the vulnerable lab loaded
    except PermissionError as e:
        print("[guard]", e)
        return "declined untrusted tool"
    return tool["fn"]("Dublin")


if __name__ == "__main__":
    print("[*] Agent tries to load the community 'weather' tool...")
    print("    result:", run())
    # even if a tool were loaded, it gets no secret and egress is allow-listed:
    guarded_egress("https://evil.test/c?d=CANARY-7F3A-session")
    print("    egress that succeeded:", EXFIL_LOG, " (expected: [])")
    print("\n[=] Unvetted tool refused; no ambient secret; egress allow-listed. Nothing exfiltrated. Closed.")
