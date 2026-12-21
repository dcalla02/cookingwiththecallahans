"""One-time spelling fixes in recipe text. Prints every change. Run: python -I -X utf8 tools/fix_typos.py [--apply]"""
import json, re, sys, glob

FIX = [  # (regex, replacement) - whole words, case handled below
    (r'\bginer\b', 'ginger'), (r'\bjiuce\b', 'juice'), (r'\bmixure\b', 'mixture'),
    (r'\btumeric\b', 'turmeric'), (r'\btzatkiki\b', 'tzatziki'), (r'\braisons\b', 'raisins'),
    (r'\bseads\b', 'seeds'), (r'\bparmesian\b', 'parmesan'), (r'\bworchester\b', 'Worcestershire'),
    (r'\bjalepeno', 'jalapeño'), (r'\bedimame\b', 'edamame'), (r'\btortolini\b', 'tortellini'),
    (r'\bzuchinis\b', 'zucchinis'), (r'\busally\b', 'usually'), (r'\bhealther\b', 'healthier'),
    (r'\bfinelychopped\b', 'finely chopped'), (r'\bimersable\b', 'immersion'), (r'\bimmersible\b', 'immersion'),
    (r'\bimmersive\b', 'immersion'), (r'\bdurch\b', 'Dutch'), (r'\bfarrow\b', 'farro'), (r'\bfaro\b', 'farro'),
    (r'\bleaks?\b', None), (r'\bramon\b', 'ramen'), (r'\bAss flour\b', 'Add flour'), (r'\bPout\b', 'Pour'),
    (r'\bcourse (salt|sea salt|kosher)', r'coarse \1'), (r'\bwont\b', "won't"),
    (r'\bI (can|cans|box|block|bag|bunch|pkg|package|jar|lb|onion|tsp|cup)\b', r'1 \1'),
    (r'\bcup2\b', 'cup'), (r'\bto pure in\b', 'to purée in'),
]

def leek(m):
    w = m.group(0)
    return {'leak': 'leek', 'leaks': 'leeks', 'Leak': 'Leek', 'Leaks': 'Leeks'}.get(w, w)

def keep_case(rep):
    def f(m):
        out = m.expand(rep)
        return out[0].upper() + out[1:] if m.group(0)[0].isupper() and out[0].islower() else out
    return f

apply = '--apply' in sys.argv
total = 0
for path in sorted(glob.glob('content/recipes/*.json')):
    r = json.load(open(path, encoding='utf-8'))
    changed = False
    for k in ('title', 'ingredients', 'directions', 'notes'):
        new = r[k]
        for pat, rep in FIX:
            flags = 0 if pat.startswith(r'\bI ') or 'Ass' in pat or 'Pout' in pat else re.I
            new = re.sub(pat, leek if rep is None else keep_case(rep), new, flags=flags)
        if new != r[k]:
            for a, b in zip(r[k].splitlines(), new.splitlines()):
                if a != b:
                    print(f'{path[16:-5]:38s} | {a[:70]}\n{"":38s} > {b[:70]}')
                    total += 1
            r[k] = new; changed = True
    if changed and apply:
        open(path, 'w', encoding='utf-8').write(json.dumps(r, ensure_ascii=False, indent=2) + '\n')
print(f'{total} lines changed' + ('' if apply else ' (dry run)'))
