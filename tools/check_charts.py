"""Validate content/charts/*.json against their recipes.

Usage: python -I tools/check_charts.py [slug ...]
Prints each chart as a text grid so it can be eyeballed, plus any errors.
Exit code 1 if any chart is invalid (the site would silently hide it).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def ingredient_rows(recipe):
    rows = [l.strip() for l in recipe.get('ingredients', '').splitlines() if l.strip()]
    return [l for l in rows if not (l.endswith(':') and len(l) < 50)]


def check(slug):
    errs = []
    cf = ROOT / 'content' / 'charts' / f'{slug}.json'
    rf = ROOT / 'content' / 'recipes' / f'{slug}.json'
    if not rf.exists():
        return [f'no recipe file for chart {slug}'], ''
    chart = json.loads(cf.read_text(encoding='utf-8'))
    ings = ingredient_rows(json.loads(rf.read_text(encoding='utf-8')))
    n = len(ings)
    if chart.get('rows') != n:
        errs.append(f'rows={chart.get("rows")} but recipe has {n} ingredient lines')
    order = chart.get('order', list(range(n)))
    if sorted(order) != list(range(n)):
        errs.append(f'order must be a permutation of 0..{n - 1}')
        order = list(range(n))
    steps = chart.get('steps') or []
    if not steps:
        errs.append('no steps')
    used = {}
    for s in steps:
        f, t, c = s.get('from'), s.get('to'), s.get('col')
        if not (isinstance(f, int) and isinstance(t, int) and isinstance(c, int)):
            errs.append(f'bad step {s}')
            continue
        if not (0 <= f <= t < n) or c < 1:
            errs.append(f'step out of range: {s}')
            continue
        for r in range(f, t + 1):
            if (r, c) in used:
                errs.append(f'step "{s["text"]}" overlaps "{used[(r, c)]}" at row {r} col {c}')
            used[(r, c)] = s['text']
    # every ingredient row should feed into something
    for r in range(n):
        if not any((r, c) in used for c in range(1, 50)):
            errs.append(f'ingredient row {r} ("{ings[order[r]] if r < len(order) and order[r] < n else "?"}") is not used by any step')
    # text preview
    cols = max([s['col'] for s in steps if isinstance(s.get('col'), int)] or [0])
    lines = [f'  [{b}]' for b in chart.get('before', [])]
    for r in range(n):
        cells = []
        for c in range(1, cols + 1):
            st = next((s for s in steps if s.get('col') == c and s.get('from', -1) <= r <= s.get('to', -1)), None)
            cells.append(('' if st is None else (st['text'] if st['from'] == r else '|'))[:22].ljust(22))
        name = ings[order[r]] if r < len(order) and order[r] < n else '?'
        lines.append(f'  {name[:40]:40s} ' + ' '.join(cells))
    return errs, '\n'.join(lines)


def main(slugs):
    sys.stdout.reconfigure(encoding="utf-8")
    d = ROOT / 'content' / 'charts'
    slugs = slugs or sorted(p.stem for p in d.glob('*.json'))
    bad = 0
    for slug in slugs:
        errs, preview = check(slug)
        status = 'OK ' if not errs else 'ERR'
        print(f'{status} {slug}')
        if '--quiet' not in sys.argv:
            print(preview)
        for e in errs:
            print('    !', e)
        bad += bool(errs)
    print(f'{len(slugs) - bad}/{len(slugs)} charts valid')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main([a for a in sys.argv[1:] if not a.startswith('--')])
