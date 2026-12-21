"""Turn _parsed.json into one JSON file per recipe under content/recipes/.

Usage: python -I tools/import_recipes.py _parsed.json content/recipes

One-time import of mom's Word docs. After this, the recipe files are the
source of truth and get edited through the /admin form.
"""
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from overrides import (BEATTY_CATEGORY, FOLDER_CATEGORY, LOOSE_CATEGORY,  # noqa: E402
                       OVERRIDES, SKIP)

SMALL = {'a', 'an', 'and', 'or', 'the', 'of', 'with', 'in', 'on', 'for', 'to', 'w/'}


def tidy_title(t):
    t = re.sub(r'\s*//\s*$', '', t).strip().rstrip(':').strip()
    if t.islower() or t.isupper():
        words = t.lower().split()
        t = ' '.join(w if (i and w in SMALL) else w[:1].upper() + w[1:] for i, w in enumerate(words))
    return t


def strip_number(step):
    return re.sub(r'^\s*\d{1,2}[.)]\s+', '', step)


def from_parsed(r):
    lines = (r['title'] or '').split('\n')
    title = tidy_title(lines[0])
    notes = [l for l in lines[1:] if l.strip()] + r['notes']
    ing = []
    for g in r['ingredients']:
        if g['heading']:
            ing.append(g['heading'].rstrip(':') + ':')
        ing.extend(g['items'])
    return {
        'title': title,
        'ingredients': '\n'.join(ing),
        'directions': '\n'.join(strip_number(s) for s in r['directions'] if s.strip(' .')),
        'notes': '\n'.join(n for n in notes if n.strip(' .')),
    }


def categories_for(f):
    if f in OVERRIDES and 'categories' in OVERRIDES[f]:
        return OVERRIDES[f]['categories']
    if f in BEATTY_CATEGORY:
        return BEATTY_CATEGORY[f]
    if f in LOOSE_CATEGORY:
        return LOOSE_CATEGORY[f]
    folder = f.split('/')[0] if '/' in f else ''
    c = FOLDER_CATEGORY.get(folder)
    return [c] if c else []


def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower().replace('&', 'and').replace("'", '').replace('’', '')).strip('-')


def body(r):
    return re.sub(r'\W+', ' ', (r['ingredients'] + ' ' + r['directions']).lower())


def main(parsed, outdir):
    recs = []
    for r in json.load(open(parsed, encoding='utf-8')):
        f = r['file']
        if f in SKIP or 'error' in r:
            continue
        rec = from_parsed(r)
        if f in OVERRIDES:
            rec.update({k: v for k, v in OVERRIDES[f].items() if k != 'categories'})
        rec['categories'] = categories_for(f)
        rec['_from'] = [f]
        recs.append(rec)

    # merge copies of the same recipe filed in two folders
    merged = []
    for rec in recs:
        def similar(m):
            sm = difflib.SequenceMatcher(None, body(m), body(rec), autojunk=False)
            return sm.real_quick_ratio() > 0.9 and sm.quick_ratio() > 0.9 and sm.ratio() > 0.9
        twin = next((m for m in merged if similar(m)), None)
        if twin:
            keep = twin if len(body(twin)) >= len(body(rec)) else rec
            for k in ('title', 'ingredients', 'directions', 'notes'):
                twin[k] = keep[k]
            twin['categories'] = sorted(set(twin['categories']) | set(rec['categories']))
            twin['_from'] += rec['_from']
        else:
            merged.append(rec)

    # different recipes that share a title get "(Version 2)"
    seen = {}
    for rec in merged:
        k = rec['title'].lower()
        seen[k] = seen.get(k, 0) + 1
        if seen[k] > 1:
            rec['title'] += f' (Version {seen[k]})'

    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    if any(out.glob('*.json')) and '--force' not in sys.argv:
        sys.exit(f'{out} already has recipes (the live site may include ones added through the form). '
                 'This one-time import would overwrite them; rerun with --force only if you are sure.')
    for old in out.glob('*.json'):
        old.unlink()
    for rec in merged:
        doc = {
            'title': rec['title'],
            'categories': rec['categories'],
            'ingredients': rec['ingredients'],
            'directions': rec['directions'],
            'notes': rec['notes'],
            'source': rec.get('source', ''),
            'photo': '',
        }
        (out / f"{slugify(rec['title'])}.json").write_text(
            json.dumps(doc, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{len(recs)} docs -> {len(merged)} recipes in {out}')
    nocat = [r['title'] for r in merged if not r['categories']]
    if nocat:
        print('NO CATEGORY:', nocat)


if __name__ == '__main__':
    main(*[a for a in sys.argv[1:] if not a.startswith('--')])
