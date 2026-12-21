// Builds the site from content/ into _site/. No dependencies: `node build.mjs`.
// Recipes live in content/recipes/*.json (edited through the /admin form);
// nothing here is specific to any one recipe.
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1'));
const OUT = path.join(ROOT, '_site');
const SITE = 'Cooking with the Callahans';
const V = Date.now().toString(36);  // cache-buster: each build gets fresh CSS/icon URLs
const CATEGORY_ORDER = ['Appetizers', 'Breakfast', 'Breads & Muffins', 'Soups', 'Salads & Sides',
  'Pasta', 'Meat & Poultry', 'Fish', 'Stews & One-Pot Meals', 'Sauces & Dressings', 'Cookies & Desserts', 'Drinks'];

const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const slug = s => s.toLowerCase().replace(/&/g, 'and').replace(/'/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const lines = s => String(s ?? '').split(/\r?\n/).map(l => l.trim()).filter(Boolean);

// tiny inline formatting: **bold**, [text](url), bare urls
function inline(s) {
  return esc(s)
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\[([^\]]+)\]\((https?:[^)\s]+|\/[^)\s]*)\)/g, '<a href="$2">$1</a>')
    .replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g, '$1<a href="$2">link</a>');
}

// paragraphs + "- " bullet lists
function prose(s) {
  const out = []; let list = null;
  for (const raw of String(s ?? '').split(/\r?\n/)) {
    const l = raw.trim();
    if (/^[-•]\s+/.test(l)) { if (!list) { list = []; out.push(list); } list.push(l.replace(/^[-•]\s+/, '')); continue; }
    list = null;
    if (l) out.push(l);
  }
  return out.map(b => Array.isArray(b) ? `<ul>${b.map(i => `<li>${inline(i)}</li>`).join('')}</ul>` : `<p>${inline(b)}</p>`).join('\n');
}

function page({ title, body, depth = 0, bodyClass = '' }) {
  const up = depth ? '../'.repeat(depth) : './';
  return `<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>${esc(title ? `${title} – ${SITE}` : SITE)}</title>
<link rel="icon" href="${up}favicon.svg?v=${V}" type="image/svg+xml">
<link rel="stylesheet" href="${up}style.css?v=${V}">
</head><body class="${bodyClass}">
<header class="site"><a class="brand" href="${up}"><img src="${up}favicon.svg?v=${V}" alt="" width="34" height="34">${SITE}</a>
<nav><a href="${up}">Recipes</a><a href="${up}tips/">Tips</a></nav></header>
<main>${body}</main>
<footer class="site">Made with love (and the occasional smoke alarm).</footer>
<button id="to-top" type="button" aria-label="Back to top" hidden>&#8593; Top</button>
<script>
(() => {
  const btn = document.getElementById('to-top');
  const onScroll = () => { btn.hidden = window.scrollY < 400; };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  btn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
    const q = document.getElementById('q');   // home page: jump straight back into the search box
    if (q) setTimeout(() => { q.focus({ preventScroll: true }); q.select(); }, 400);
  });
})();
</script>
</body></html>`;
}

function chartHtml(r) {
  // Tabular recipe card. chart = { before: [text], rows: N, steps: [{ text, from, to, col }] }
  // Rows are the recipe's ingredient lines (headings skipped); each step is a cell in column
  // `col` spanning rows from..to (0-based) - the ingredients or earlier results it combines.
  // If the ingredient count no longer matches `rows` (recipe was edited), the chart is skipped.
  const chart = r.chart;
  if (!chart?.steps?.length) return '';
  const all = lines(r.ingredients).filter(l => !(/:$/.test(l) && l.length < 50));
  if (all.length !== chart.rows) return '';
  // optional `order`: display order of ingredient indexes, so a step can span ingredients
  // that aren't next to each other in the recipe text
  const order = chart.order || all.map((_, i) => i);
  if (order.length !== all.length || new Set(order).size !== all.length) return '';
  const ings = order.map(i => all[i]);
  const cols = Math.max(...chart.steps.map(s => s.col));
  const grid = Array.from({ length: ings.length }, () => Array(cols + 1).fill(null));
  for (const s of chart.steps) {
    grid[s.from][s.col] = { text: s.text, span: s.to - s.from + 1 };
    for (let i = s.from + 1; i <= s.to; i++) grid[i][s.col] = 'covered';
  }
  const pre = (chart.before || []).map(t => `<tr><td class="pre" colspan="${cols + 1}">${esc(t)}</td></tr>`).join('');
  const rows = ings.map((ing, i) => {
    let tds = `<td class="ing">${esc(ing)}</td>`;
    for (let c = 1; c <= cols; c++) {
      const cell = grid[i][c];
      if (cell === 'covered') continue;
      tds += cell ? `<td class="step" rowspan="${cell.span}">${esc(cell.text)}</td>` : '<td class="empty"></td>';
    }
    return `<tr>${tds}</tr>`;
  }).join('');
  return `<section class="chart"><h2>At a glance</h2><table class="recipe-chart">${pre}${rows}</table></section>`;
}

function recipePage(r) {
  const ing = lines(r.ingredients).map(l => /:$/.test(l) && l.length < 50
    ? `</ul><h3>${esc(l.replace(/:$/, ''))}</h3><ul>` : `<li>${inline(l)}</li>`).join('');
  const dirs = lines(r.directions);
  const cats = (r.categories || []).map(c => `<a class="chip" href="../../#${slug(c)}">${esc(c)}</a>`).join('');
  const body = `
<article class="recipe">
  <p class="back"><a id="back" href="../../">&larr; Back to recipes</a></p>
  <p class="crumbs">${cats}</p>
  <h1>${esc(r.title)}</h1>
  ${r.photo ? `<img class="photo" src="../../${esc(r.photo.replace(/^\//, ''))}" alt="">` : ''}
  <button class="print" onclick="window.print()">Print</button>
  <div class="cols">
    <section class="ingredients"><h2>Ingredients</h2><ul>${ing}</ul></section>
    ${dirs.length ? `<section class="directions"><h2>Directions</h2><ol>${dirs.map(d => `<li>${inline(d)}</li>`).join('')}</ol></section>` : ''}
  </div>
  ${r.notes ? `<section class="notes"><h2>Notes</h2>${prose(r.notes)}</section>` : ''}
  ${r.source ? `<p class="source">Source: ${inline(r.source)}</p>` : ''}
  ${chartHtml(r)}
</article>`.replace(/<ul><\/ul>/g, '');
  const backScript = `<script>
document.getElementById('back').addEventListener('click', e => {
  // came here from our own recipe list (maybe a search)? go back to exactly that view
  try { if (document.referrer && new URL(document.referrer).origin === location.origin && history.length > 1) { e.preventDefault(); history.back(); } } catch (_) {}
});
</script>`;
  return page({ title: r.title, body: body + backScript, depth: 2 });
}

function indexPage(recipes) {
  const cats = [...new Set(recipes.flatMap(r => r.categories))]
    .sort((a, b) => (CATEGORY_ORDER.indexOf(a) + 1 || 99) - (CATEGORY_ORDER.indexOf(b) + 1 || 99) || a.localeCompare(b));
  const sections = cats.map(c => {
    const items = recipes.filter(r => r.categories.includes(c)).sort((a, b) => a.title.localeCompare(b.title));
    return `<section class="category" id="${slug(c)}"><h2>${esc(c)} <span class="count">${items.length}</span></h2><ul class="recipe-list">
${items.map(r => `<li data-search="${esc((r.title + ' ' + r.ingredients).toLowerCase())}"><a href="recipes/${r.slug}/">${esc(r.title)}</a></li>`).join('\n')}
</ul></section>`;
  }).join('\n');
  const jump = cats.map(c => `<a class="chip" href="#${slug(c)}">${esc(c)}</a>`).join('');
  const body = `
<div class="hero"><h1>${SITE}</h1><p>${recipes.length} family recipes</p>
<input id="q" type="search" placeholder="Search recipes or ingredients…" autocomplete="off"></div>
<p class="jump">${jump}</p>
<div id="none" hidden>No recipes match that search.</div>
${sections}
<script>
const q = document.getElementById('q');
function applySearch() {
  const terms = q.value.toLowerCase().split(/\\s+/).filter(Boolean);
  let any = false;
  document.querySelectorAll('.category').forEach(sec => {
    let shown = 0;
    sec.querySelectorAll('li').forEach(li => {
      const hit = terms.every(t => li.dataset.search.includes(t));
      li.hidden = !hit; if (hit) shown++;
    });
    sec.hidden = !shown; if (shown) any = true;
  });
  document.getElementById('none').hidden = any;
}
// keep the search in the address (?q=chicken) so Back from a recipe returns to the same results
q.addEventListener('input', () => {
  const url = new URL(location.href);
  if (q.value.trim()) url.searchParams.set('q', q.value); else url.searchParams.delete('q');
  history.replaceState(null, '', url);
  applySearch();
});
function restoreSearch() {
  const fromUrl = new URLSearchParams(location.search).get('q') || '';
  if (fromUrl || q.value) { q.value = fromUrl || q.value; applySearch(); }
}
restoreSearch();
window.addEventListener('pageshow', restoreSearch);  // also when the browser restores the page from cache
</script>`;
  return page({ title: '', body, bodyClass: 'home' });
}

function tipsPage(tips) {
  const body = `<article class="tips"><h1>${esc(tips.title || 'Tips')}</h1>
${(tips.sections || []).map(s => `<section><h2>${esc(s.heading)}</h2>${prose(s.body)}</section>`).join('\n')}</article>`;
  return page({ title: tips.title || 'Tips', body, depth: 1 });
}

function write(rel, content) {
  const f = path.join(OUT, rel);
  fs.mkdirSync(path.dirname(f), { recursive: true });
  fs.writeFileSync(f, content);
}

// ---- build ----
fs.rmSync(OUT, { recursive: true, force: true });
const dir = path.join(ROOT, 'content', 'recipes');
const recipes = fs.readdirSync(dir).filter(f => f.endsWith('.json')).map(f => {
  const r = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
  r.slug = f.replace(/\.json$/, '');
  const chartFile = path.join(ROOT, 'content', 'charts', f);
  if (fs.existsSync(chartFile)) r.chart = JSON.parse(fs.readFileSync(chartFile, 'utf8'));
  r.categories = r.categories?.length ? r.categories : ['Uncategorized'];
  return r;
});
for (const r of recipes) write(`recipes/${r.slug}/index.html`, recipePage(r));
write('index.html', indexPage(recipes));
write('tips/index.html', tipsPage(JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'tips.json'), 'utf8'))));
fs.copyFileSync(path.join(ROOT, 'site', 'style.css'), path.join(OUT, 'style.css'));
fs.copyFileSync(path.join(ROOT, 'site', 'favicon.svg'), path.join(OUT, 'favicon.svg'));
write('robots.txt', 'User-agent: *\nDisallow: /\n');
const media = path.join(ROOT, 'media');
if (fs.existsSync(media)) fs.cpSync(media, path.join(OUT, 'media'), { recursive: true });
if (fs.existsSync(path.join(ROOT, 'CNAME'))) fs.copyFileSync(path.join(ROOT, 'CNAME'), path.join(OUT, 'CNAME'));
console.log(`Built ${recipes.length} recipes -> _site/`);
