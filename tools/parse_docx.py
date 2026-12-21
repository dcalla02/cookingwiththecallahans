"""Read every .docx under a folder and interpret it as a recipe.

Usage: python -I parse_docx.py <docx_dir> <out.json>

Mom's template is a 2-column table: row 1 = title (merged), middle rows =
ingredients (col 1 then col 2), last row = directions (merged). Text outside
the table becomes notes. Docs without a table fall back to markers
("Ingredients:", "Directions:") or a quantity-based heuristic.
"""
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

# Wingdings/Symbol-font fraction glyphs that old .doc files sometimes use
SYM = {'F0BC': '¼', 'F0BD': '½', 'F0BE': '¾'}


def para_text(p):
    out = []
    for el in p.iter():
        tag = el.tag
        if tag == W + 't':
            out.append(el.text or '')
        elif tag == W + 'tab':
            out.append(' ')
        elif tag in (W + 'br', W + 'cr'):
            out.append('\n')
        elif tag == W + 'sym':
            out.append(SYM.get((el.get(W + 'char') or '').upper(), ''))
    return ''.join(out)


def clean(s):
    s = s.replace('\u00a0', ' ').replace('\u2011', '-')
    s = re.sub(r'[ \t]+', ' ', s)
    return s.strip()


def read_doc(path):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read('word/document.xml'))
    body = root.find(W + 'body')
    blocks = []  # ('p', text) or ('tbl', rows) ; rows = [[(col, span, text)]]
    for child in body:
        if child.tag == W + 'p':
            blocks.append(('p', clean(para_text(child))))
        elif child.tag == W + 'tbl':
            rows = []
            for tr in child.findall(W + 'tr'):
                col = 1
                cells = []
                for tc in tr.findall(W + 'tc'):
                    span_el = tc.find(f'{W}tcPr/{W}gridSpan')
                    span = int(span_el.get(W + 'val')) if span_el is not None else 1
                    lines = []
                    for p in tc.iter(W + 'p'):
                        lines.extend(clean(x) for x in para_text(p).split('\n'))
                    cells.append((col, span, '\n'.join(lines).strip()))
                    col += span
                rows.append(cells)
            blocks.append(('tbl', rows))
    return blocks


def nonempty(lines):
    return [l for l in lines if l.strip()]


QTY = re.compile(r'^\s*(\d|[¼½¾⅓⅔⅛]|one |two |three |a |an |pinch|dash|handful|salt|pepper|juice|zest|\(|- |• )', re.I)


def interpret_table(rows, outside_before, outside_after):
    title, directions, groups, extra = '', [], [], []
    rows = [r for r in rows if any(c[2] for c in r)] or rows
    if rows and len(rows[0]) == 1:
        title = rows[0][0][2]
        rows = rows[1:]
    if rows and len(rows[-1]) == 1:
        directions = nonempty(rows[-1][0][2].split('\n'))
        rows = rows[:-1]
    col1, col2 = [], []
    for r in rows:
        if len(r) == 1:
            # a merged row in the middle: treat as a sub-heading or extra text
            col1.extend(nonempty(r[0][2].split('\n')))
            continue
        for c in r:
            target = col1 if c[0] == 1 else col2
            target.extend(nonempty(c[2].split('\n')))
    if col2 and col2[0].rstrip().endswith(':'):
        groups = [('', col1), (col2[0].rstrip(':').strip(), col2[1:])]
    else:
        groups = [('', col1 + col2)]
    if not title:
        pre = nonempty(outside_before)
        if pre:
            title, outside_before = pre[0], pre[1:]
    extra = nonempty(outside_before) + nonempty(outside_after)
    return title, groups, directions, extra


MARK = re.compile(r'^(i?ngredients?|directions?|instructions?|method|preparation|recipe notes?|notes?)\s*:?\s*(.*)$', re.I)

# Web-page clutter that came along when recipes were copied from blogs
JUNK = re.compile(r'^([<>/]|top of form|bottom of form|did you make a recipe\??|tag @.*|©.*|this delicious recipe brought to you by.*)$', re.I)
META = re.compile(r'^(yield|prep time|cook time|total time|servings?)\s*:', re.I)


def interpret_flat(lines):
    lines = [l for l in nonempty(lines) if not JUNK.match(l.strip())]
    meta = [l for l in lines if META.match(l)]
    lines = [l for l in lines if not META.match(l)]
    if not lines:
        return '', [], [], []
    title, rest = lines[0], lines[1:]
    sections = {'pre': []}
    cur = 'pre'
    for l in rest:
        m = MARK.match(l)
        if m and len(l) < 40:
            key = m.group(1).lower()
            cur = ('ing' if key.startswith('ingred') else
                   'notes' if key.startswith(('note', 'recipe note')) else 'dir')
            sections.setdefault(cur, [])
            if m.group(2):
                sections[cur].append(m.group(2))
            continue
        sections.setdefault(cur, []).append(l)
    if 'ing' in sections or 'dir' in sections:
        # all-caps lines like "SHORTBREAD CRUST" are sub-headings; drop blog footnote digits ("pieces1")
        ing = [(l.title() + ':') if (l.isupper() and len(l) < 30) else re.sub(r'(?<=[a-z])[12]$', '', l)
               for l in sections.get('ing', [])]
        dirs = sections.get('dir', [])
        notes = meta + sections.get('pre', []) + sections.get('notes', [])
        return title, [('', ing)], dirs, notes
    # heuristic: leading run of quantity-looking/short lines = ingredients
    ing, dirs, notes = [], [], []
    i = 0
    while i < len(rest) and (QTY.match(rest[i]) or (len(rest[i]) < 45 and not rest[i].endswith('.'))):
        ing.append(rest[i])
        i += 1
    dirs = rest[i:]
    return title, [('', ing)], dirs, notes


def interpret(blocks):
    tables = [b for b in blocks if b[0] == 'tbl']
    if tables:
        first = blocks.index(tables[0])
        before = [b[1] for b in blocks[:first] if b[0] == 'p']
        after = []
        for b in blocks[first + 1:]:
            if b[0] == 'p':
                after.append(b[1])
            else:  # later tables: flatten their text into notes
                for r in b[1]:
                    after.extend(c[2] for c in r)
        t, g, d, e = interpret_table(tables[0][1], before, after)
        return 'table', t, g, d, e
    lines = []
    for b in blocks:
        lines.extend(b[1].split('\n'))
    t, g, d, e = interpret_flat(lines)
    return 'flat', t, g, d, e


def main(src, out):
    src = Path(src)
    recs = []
    for f in sorted(src.rglob('*.docx')):
        rel = f.relative_to(src).as_posix()
        try:
            kind, title, groups, dirs, extra = interpret(read_doc(f))
        except Exception as ex:  # noqa: BLE001
            recs.append({'file': rel, 'error': str(ex)})
            continue
        recs.append({
            'file': rel,
            'folder': rel.split('/')[0] if '/' in rel else '',
            'kind': kind,
            'title': title,
            'ingredients': [{'heading': h, 'items': items} for h, items in groups if items],
            'directions': dirs,
            'notes': extra,
        })
    Path(out).write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(recs)} docs -> {out}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
