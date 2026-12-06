#!/usr/bin/env python3
# ENSO ad-hoc local override (#181, 2026-12-06): pushes the approved, enabled replacements of the
# AIgility Dictation master note to VoiceInk through Companion API v1 and reads them back.
# Revalidate the marker/table contract (plugin src/dictionary.ts) and POST /v1/dictionary if either changes.
"""Usage: apply_dictionary_master.py <master.md> [--dry-run]

Endpoint and token come from VOICEINK_ENDPOINT/VOICEINK_TOKEN or the production connection.json.
Only upserts: never deletes native entries. Vocabulary is left to the plugin's review flow.
"""
import html, json, os, plistlib, re, sys, urllib.request

def table(source, name):
    start, end = f"<!-- voiceink-companion:{name}:start -->", f"<!-- voiceink-companion:{name}:end -->"
    body = source[source.index(start) + len(start):source.index(end)]
    lines = [l.strip() for l in body.splitlines() if l.strip()]
    cells = lambda l: [html.unescape(c.strip()) for c in l[1:-1].split("|")]
    header = cells(lines[0])
    return [dict(zip(header, cells(l))) for l in lines[2:]]

def connection():
    if os.environ.get("VOICEINK_ENDPOINT") and os.environ.get("VOICEINK_TOKEN"):
        return os.environ["VOICEINK_ENDPOINT"], os.environ["VOICEINK_TOKEN"]
    path = os.path.expanduser("~/Library/Application Support/com.prakashjoshipax.VoiceInk.GPL/Companion/connection.json")
    with open(path, "rb") as f:
        raw = f.read()
    data = json.loads(raw) if raw.lstrip().startswith(b"{") else plistlib.loads(raw)
    return data["endpoint"], data["token"]

def call(endpoint, token, path, body=None):
    req = urllib.request.Request(endpoint + path, method="POST" if body else "GET",
                                 data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)

def wanted(master):
    out = []
    for row in table(master, "replacements"):
        if row["status"] != "approved" or row["enabled"] != "true":
            continue
        native = next((s.split(":", 1)[1] for s in json.loads(row["sources"]) if s.startswith("voiceink:")), None)
        out.append({"id": native, "originalText": ", ".join(json.loads(row["originals"])), "replacementText": row["replacement"]})
    return out

def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    if len(args) != 1:
        sys.exit(__doc__)
    master = open(args[0], encoding="utf-8").read()
    endpoint, token = connection()
    current = call(endpoint, token, "/v1/dictionary")
    native = {r["id"].upper(): r for r in current["replacements"]}
    ops = []
    for w in wanted(master):
        n = native.get((w["id"] or "").upper())
        if n and n["originalText"] == w["originalText"] and n["replacementText"] == w["replacementText"] and n["isEnabled"]:
            continue
        if not n and any(r["replacementText"] == w["replacementText"] and r["originalText"] == w["originalText"] for r in current["replacements"]):
            continue
        op = {"kind": "replacement", "action": "upsert", "originalText": w["originalText"],
              "replacementText": w["replacementText"], "isEnabled": True}
        if n:
            op["id"] = n["id"]
        ops.append(op)
    print(json.dumps({"endpoint": endpoint, "pending": len(ops), "operations": ops}, ensure_ascii=False, indent=1))
    if not ops or "--dry-run" in sys.argv:
        return
    call(endpoint, token, "/v1/dictionary", {"expectedRevision": current["revision"], "operations": ops})
    after = call(endpoint, token, "/v1/dictionary")
    have = {(r["originalText"], r["replacementText"]) for r in after["replacements"] if r["isEnabled"]}
    missing = [w for w in wanted(master) if (w["originalText"], w["replacementText"]) not in have]
    print(json.dumps({"applied": len(ops), "missing_after_readback": missing}, ensure_ascii=False))
    sys.exit(1 if missing else 0)

if __name__ == "__main__":
    main()
