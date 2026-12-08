"""Print every question of the given weeks compactly (for writing step explanations)."""
import json, re, sys
t = open(sys.argv[2] if len(sys.argv) > 2 else 'physics-study-guide.html').read()
D = json.loads(re.search(r'const D=(\{.*?\});\n', t, re.S).group(1))
weeks = {int(w) for w in sys.argv[1].split(',')}
for q in D['Q']:
    if q['w'] not in weeks: continue
    print(f"\n## W{q['w']} {q['src']} | {q['title']}\nQ: {q['text']}")
    for k, s in enumerate(q['steps'], 1):
        print(f"  {k}. {s[0]} :: {s[1]}")
    print(f"  ANS: {q['ans']}")
