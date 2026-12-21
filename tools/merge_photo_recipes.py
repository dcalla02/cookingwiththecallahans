"""Merge transcribed photo recipes (_photo_recipes/batch*/) into content/recipes/.

Usage: python -I -X utf8 tools/merge_photo_recipes.py          (dry run: prints the plan)
       python -I -X utf8 tools/merge_photo_recipes.py --apply  (writes new recipe files)

- batch7 files replace same-slug files from batch1-6 (they are completed versions).
- Same recipe photographed more than once -> merged into one (most complete text, all photos).
- Same as a recipe already on the site (ingredient overlap >= 0.85) -> skipped.
- Same name as a site recipe but different content -> added as "<Title> (Version N)".
- Never overwrites an existing content/recipes file.
Writes _photo_recipes/REVIEW.md listing skipped duplicates and every [?] uncertainty.
"""
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOP = set('cup cups tsp tbsp tbl tbs t c oz lb lbs and or of the a to in with for chopped sliced diced minced '
           'large small medium fresh ground teaspoon teaspoons tablespoon tablespoons pound pounds can pkg '
           'package optional taste about into'.split())
CATS = ['Appetizers', 'Breakfast', 'Breads & Muffins', 'Soups', 'Salads & Sides', 'Pasta', 'Meat & Poultry',
        'Fish', 'Stews & One-Pot Meals', 'Sauces & Dressings', 'Cookies & Desserts', 'Drinks']


def toks(r):
    return {w for w in re.findall(r'[a-z]+', (r.get('ingredients') or '').lower()) if w not in STOP and len(w) > 2}


def jac(a, b):
    return len(a & b) / max(1, len(a | b))


def norm(t):
    t = re.sub(r'\(version \d+\)', '', t.lower())
    t = re.sub(r"\b(mama|mammy|granny|great-granny|nicki|lisa nelson|katie|mom)[’'`]?s\b", '', t)
    return re.sub(r'[^a-z]', '', t)


def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower().replace('&', 'and').replace("'", '').replace('’', '')
                  .replace('"', '')).strip('-')


def size(r):
    return len(r.get('ingredients', '')) + len(r.get('directions', '')) + len(r.get('notes', ''))


def main():
    apply = '--apply' in sys.argv
    # load photo recipes. A batch7 file replaces the batch1-6 file with the same slug
    # (batch7 holds completed versions); otherwise every transcription is kept and compared.
    b7 = {Path(f).stem: f for f in glob.glob(str(ROOT / '_photo_recipes' / 'batch7' / '*.json'))}
    photo = []
    for f in sorted(glob.glob(str(ROOT / '_photo_recipes' / 'batch[1-6]' / '*.json'))):
        if Path(f).stem in b7:
            continue
        photo.append(json.load(open(f, encoding='utf-8')))
    photo += [json.load(open(f, encoding='utf-8')) for f in b7.values()]

    # merge repeats among photo recipes
    merged = []
    for r in photo:
        twin = next((m for m in merged if norm(m['title']) == norm(r['title']) and jac(toks(m), toks(r)) >= 0.8), None)
        if twin:
            keep, other = (twin, r) if size(twin) >= size(r) else (r, twin)
            photos = list(dict.fromkeys(keep['photos'] + other['photos']))
            unc = keep.get('uncertain', []) if keep is twin else r.get('uncertain', [])
            twin.update({k: v for k, v in keep.items()})
            twin['photos'], twin['uncertain'] = photos, unc
        else:
            merged.append(dict(r))

    existing = {p.stem: json.load(open(p, encoding='utf-8')) for p in (ROOT / 'content' / 'recipes').glob('*.json')}
    plan_add, plan_skip = [], []
    titles_taken = {norm(e['title']): e['title'] for e in existing.values()}
    for r in merged:
        best = max(existing.values(), key=lambda e: jac(toks(r), toks(e)))
        score = jac(toks(r), toks(best))
        if score >= 0.85:
            plan_skip.append((r, best['title'], score))
            continue
        title = r['title']
        if norm(title) in titles_taken:
            n = 2
            while f'{titles_taken[norm(title)]} (Version {n})'.lower() in {e['title'].lower() for e in existing.values()} | \
                    {a['title'].lower() for a in plan_add}:
                n += 1
            title = f'{titles_taken[norm(title)]} (Version {n})'
        else:
            titles_taken[norm(title)] = title
        cats = [c for c in r.get('categories', []) if c in CATS] or ['Cookies & Desserts']
        doc = {'title': title, 'categories': cats, 'ingredients': r.get('ingredients', ''),
               'directions': r.get('directions', ''), 'notes': r.get('notes', ''), 'source': r.get('source', ''),
               'photo': ''}
        plan_add.append(doc | {'_photos': r['photos'], '_uncertain': r.get('uncertain', [])})

    # report
    lines = ['# Photo recipe import review', '',
             f'{len(photo)} transcriptions -> {len(merged)} distinct recipes -> '
             f'{len(plan_add)} added, {len(plan_skip)} skipped as already on the site.', '',
             '## Skipped (already on the site)', '']
    lines += [f'- {r["title"]} = "{t}" ({s:.0%} same ingredients) – photos {", ".join(r["photos"])}' for r, t, s in plan_skip]
    lines += ['', '## Added as a second version of a site recipe', '']
    lines += [f'- {a["title"]} – photos {", ".join(a["_photos"])}' for a in plan_add if '(Version' in a['title']]
    lines += ['', '## Words that could not be read confidently (marked [?] in the recipe)', '']
    for a in plan_add:
        for u in a['_uncertain']:
            lines.append(f'- **{a["title"]}**: {u}')
    lines += ['', '## Recipes with no directions', '']
    lines += [f'- {a["title"]}' for a in plan_add if not a['directions'].strip()]
    (ROOT / '_photo_recipes' / 'REVIEW.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    print(lines[2])
    if apply:
        out = ROOT / 'content' / 'recipes'
        for a in plan_add:
            f = out / f'{slugify(a["title"])}.json'
            if f.exists():
                print('EXISTS, not overwritten:', f.name)
                continue
            doc = {k: v for k, v in a.items() if not k.startswith('_')}
            f.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('written')


if __name__ == '__main__':
    main()
