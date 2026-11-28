"""Apply literal replacements: python3 tools/patch.py file < pairs.json  (list of [old, new])."""
import json, sys
path = sys.argv[1]
s = open(path, encoding="utf-8").read()
for a, b in json.load(sys.stdin):
    if a not in s:
        sys.exit(f"NOT FOUND: {a[:80]}")
    s = s.replace(a, b)
open(path, "w", encoding="utf-8").write(s)
print("patched", path)
