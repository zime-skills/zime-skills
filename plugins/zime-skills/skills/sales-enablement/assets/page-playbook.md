A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="claude:search" content="A product sales playbook for one product: who buys it, pains, value points, discovery questions, objections, proof, competitors, pricing talk and sales process. Each line shows where it came from (the team's document, real sales calls or public pages), what customers say on won and lost deals, how rep responded, and the learning from wins and from losses. Dark header, tab per section, white content.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
/* The playbook's own content: plain lists, key point boxes and the top lines list. The theme is in the shared block. */
.list{border-top:1px solid var(--z-line);list-style:none;margin:0 0 20px;padding:0;font-size:13px}.list li{display:flex;gap:4px 12px;align-items:baseline;flex-wrap:wrap;padding:12px 0;border-bottom:1px solid var(--z-line);color:var(--z-body)}
.list li b{color:var(--z-ink);font-weight:600;flex:0 0 260px}.list li .r{margin-left:auto;font-size:12px;color:var(--z-muted)}
.take{margin:0 0 16px;padding:14px 16px;background:var(--z-soft);border:1px solid var(--z-line);border-radius:10px;font-size:13px}.take ul{margin:0;padding-left:18px;color:var(--z-body)}.take li{margin:4px 0}.take .z-links{margin-top:8px}
.lb{display:block;margin-bottom:4px;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--z-muted)}
.top{border-top:1px solid var(--z-line);list-style:none;margin:0 0 20px;padding:0;counter-reset:n;font-size:13px}.top li{counter-increment:n;display:grid;grid-template-columns:28px minmax(0,1fr);gap:4px 10px;padding:12px 0;border-bottom:1px solid var(--z-line)}.top li::before{content:counter(n);font-weight:600;color:var(--z-muted)}.top b{font-weight:600}.top li>:not(b){grid-column:2}.top .r{display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:12px;color:var(--z-muted)}
@media(max-width:860px){.list li b{flex:1 1 60%}.list li .r{margin-left:0;flex-basis:100%}}
@@css@@
</style>
</head>
<body>
@@header@@
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>
<script>
@@js@@
/* The playbook page. P is the data on screen: ZP swaps its contents in place for a version view, a restore or a refresh. */
const P = __DATA__;
const $ = (s) => document.querySelector(s), el = ZP.el, plural = ZP.plural, SRC = ZP.SRC;
const short = (n) => String(n || '').replace(/^\s*\d+\s*[.):-]\s*/, '').replace(/\s*\(.*\)\s*$/, '').trim() || String(n || '');
const withDoc = () => P.mode === 'document';
const stageLabel = () => (P.stage && (P.stage.label || short(P.stage.name))) || '';
const title = () => ZP.named(P.subject) + (stageLabel() ? ' ' + stageLabel() : '') + ' playbook';
const dates = () => (P.range ? 'Deals from ' + ZP.fmtDate(P.range.from) + ' to ' + ZP.fmtDate(P.range.to) : '');
const allRows = () => P.sections.flatMap((s) => s.rows.map((r) => ({ s, r })));
const sides = (r) => ZP.SIDES.filter((k) => r[k] && (r[k].say || (r[k].quotes || []).length));
const quotesOf = (r) => sides(r).flatMap((k) => r[k].quotes || []);
const dealIds = (r) => [...new Set(sides(r).flatMap((k) => r[k].dealIds || []))];
const changes = () => (withDoc() ? allRows().filter((x) => x.r.check && x.r.check !== 'confirmed' && ZP.shown(x.r)) : []);
/* One entry per point in the lists that cross sections. */
const once = (list) => { const seen = new Set(); return list.filter((x) => { const k = String(x.r.title || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim(); return !seen.has(k) && seen.add(k); }); };
const links = (list) => { const d = el('div', 'z-links'); (list || []).filter((x) => ZP.safe(x.url)).forEach((x) => d.append(ZP.link(x.label || x.url.split('/')[2], x.url))); return d; };
/* The calls behind the page: the calls list of the build when it has one, plus every call a quote names. */
function calls() {
  const by = {}, name = (id) => ((P.deals || []).find((d) => d.id === id) || {}).name;
  const add = (url, t, id, date) => { if (ZP.safe(url) && !by[url]) by[url] = { t: t || 'Open call', url, sub: [name(id), ZP.fmtDate(date)].filter(Boolean).join(' \u00B7 ') }; };
  (P.calls || []).forEach((c) => add(c.url, c.name, c.dealId, c.date)); allRows().forEach((x) => quotesOf(x.r).forEach((q) => add(q.callUrl, q.call, q.dealId, q.date)));
  return Object.values(by);
}
function table(rows) {
  const list = rows.filter(ZP.keep); if (!list.length) return el('p', 'z-note', rows.length ? 'No rows need review.' : '');
  const g = ZP.rowGrid(list);
  list.forEach((r) => { if (!r.publicNote) return; const c1 = [...g.querySelectorAll('.z-row')].find((x) => x.dataset.id === String(r.id)).firstChild; c1.insertBefore(el('p', 'z-fol', 'Public pages say: ' + r.publicNote), c1.querySelector('.z-links')); });
  return g;
}
const box = (label, items, text) => { const d = el('div', 'take'); d.append(el('span', 'lb', label)); if (text) d.append(el('p', '', text)); if ((items || []).length) { const ul = el('ul'); items.forEach((x) => ul.append(el('li', '', x))); d.append(ul); } return d; };
function sectionView(s) {
  const f = document.createDocumentFragment();
  f.append(ZP.sectionHead(s.title || s.tab, s.rows), (s.takeaways || []).length ? box('Key points', s.takeaways) : '', ZP.needsNote(), table(s.rows));
  return f;
}
const firstLine = (r) => { const x = ZP.lines([{ rows: [r] }])[0]; return x ? el('p', '', x.line.text) : ''; };
const topList = (rows, tail) => { const ol = el('ol', 'top'); rows.forEach((x) => { const li = el('li'), a = el('a', '', x.r.title), b = el('b'), r = el('span', 'r', x.s.tab || x.s.title); a.href = '#' + x.s.key; b.append(a); tail(x, r); li.append(b, firstLine(x.r), r); ol.append(li); }); return ol; };
function overview() {
  const f = document.createDocumentFragment(), ab = P.product && P.product.about, ch = changes(), br = P.stage && P.stage.brief;
  f.append(ZP.reviewBar(), ZP.tiles());
  if (br) { f.append(ZP.sectionHead('The ' + stageLabel() + ' stage in short')); [['Goal of this stage', null, br.goal], ['Who joins from the buyer', br.joins], ['What must be true to move on', br.exit], ['Next step to ask for', null, br.nextStep]].forEach((x) => { if ((x[1] || []).length || x[2]) f.append(box(x[0], x[1], x[2])); }); }
  if (P.summary || (ab && ab.text)) { f.append(ZP.sectionHead('Summary')); if (P.summary) f.append(el('p', '', P.summary)); if (ab && ab.text) { const d = box('About ' + P.subject.name, null, ab.text); d.append(links(ab.links)); f.append(d); } }
  if (ch.length) { const p = el('div', 'z-note'); p.append(ZP.num(ch.length, 'line', '#changes'), ' to add to your playbook.'); f.append(p); }
  const top = once(allRows().filter((x) => ZP.shown(x.r) && dealIds(x.r).length && firstLine(x.r)).sort((a, b) => dealIds(b.r).length - dealIds(a.r).length)).slice(0, 5);
  if (top.length) f.append(ZP.sectionHead('Top lines'), topList(top, (x, r) => r.append(ZP.dealCount(dealIds(x.r).length, 'deal', x.r.title, dealIds(x.r), '', x.r))));
  return f;
}
/* By stage: the stage is read from each quote, then from the row. */
const rowStages = (r) => { const q = [...new Set(quotesOf(r).map((x) => x.stage).filter(Boolean))]; return q.length ? q : r.stage ? [r.stage] : []; };
function byStage() { if (P.stage || !(P.stages || []).length) return []; return P.stages.map((n) => ({ n, rows: once(allRows().filter((x) => ZP.shown(x.r) && rowStages(x.r).includes(n))) })).filter((g) => g.rows.length); }
/* A long stage shows its first lines; the rest open on a click. The choice stays while the page is open. */
const STAGE_ROWS = 5, opened = {};
function stagesView() {
  const f = document.createDocumentFragment();
  byStage().forEach((g) => {
    const ol = topList(g.rows, (x, r) => sides(x.r).forEach((k) => r.append(ZP.chip(k))));
    f.append(ZP.sectionHead(short(g.n)), ol);
    if (g.rows.length <= STAGE_ROWS + 1) return;
    const rest = [...ol.children].slice(STAGE_ROWS), more = el('button', 'z-more'); more.type = 'button'; more.style.margin = '-10px 0 20px';
    const set = () => { rest.forEach((li) => { li.style.display = opened[g.n] ? '' : 'none'; }); more.textContent = opened[g.n] ? 'Show less' : 'Show ' + rest.length + ' more'; more.setAttribute('aria-expanded', String(!!opened[g.n])); };
    more.onclick = () => { opened[g.n] = !opened[g.n]; set(); }; set(); f.append(more);
  });
  return f;
}
function changesView() {
  const f = document.createDocumentFragment(), ch = changes().map((x) => x.r);
  f.append(ZP.needsNote());
  f.append(ZP.sectionHead('Add to your playbook', ch), table(ch));
  return f;
}
function sources() {
  const f = document.createDocumentFragment(), ul = el('ul', 'list'), fl = P.filter || {};
  const add = (k, t, r) => { const li = el('li'); li.append(el('b', '', k), el('span', '', t)); if (r) li.append(el('span', 'r', r)); ul.append(li); };
  const plain = (h, list, head) => { const items = (list || []).map(ZP.reader).filter(Boolean); if (!items.length) return; const q = el('ul', 'list'); items.forEach((c) => { const li = el('li'); li.append(el('span', '', c)); q.append(li); }); f.append(ZP.sectionHead(head ? head(items.length) : h), q); };
  f.append(ZP.sectionHead('Where each line comes from'));
  if (P.stage) add('Deal stage', 'Only calls held while the deal was in this stage, as named in your CRM.', P.stage.name);
  if (withDoc()) add(SRC.doc, 'Lines copied word for word from your document. Everything else comes from calls or public pages.', P.document && P.document.name);
  else add('Structure', 'No document was given, so the default playbook sections were used.', '');
  add('Your calls', 'What customers and reps said on recorded calls ' + (ZP.LENS.indexOf(P.subject.type) >= 0 ? 'for the ' + ZP.named(P.subject) : 'where this ' + P.subject.type + ' came up') + ', from Zime.', dates());
  if ((fl.outcomes || []).length) add('Deals used', 'The deals picked for this build: ' + fl.outcomes.join(', ').replace(/, ([^,]*)$/, ' and $1') + ' deals, ' + ((fl.stages || []).length ? 'in ' + fl.stages.map(short).join(', ') : 'any stage') + '.', '');
  add(SRC.web, 'Public pages, each with its link.', 'Read ' + ZP.fmtDate(P.builtAt)); f.append(ul);
  const l = []; allRows().forEach((x) => (x.r.links || []).forEach((y) => { if (ZP.safe(y.url) && !l.some((z) => z.url === y.url)) l.push(y); }));
  if (l.length) { const q = el('ul', 'list'); l.forEach((y) => { const li = el('li'); li.append(links([y]).firstChild, el('span', 'r', y.url.split('/')[2])); q.append(li); }); f.append(ZP.sectionHead('Public pages linked'), q); }
  plain('Check before reps use this', P.checks); plain('', P.asked, (n) => plural(n, 'question') + ' sent to Ask Zime');
  return f;
}
function show(key) {
  const v = $('#view'), s = P.sections.find((x) => x.key === key); v.textContent = '';
  v.append(key === 'sources' ? sources() : key === 'changes' ? changesView() : key === 'stages' ? stagesView() : s ? sectionView(s) : overview());
}
function render() {
  ZP.head({ eyebrow: 'Playbook \u00B7 ' + P.company, title: title(), sub: [dates(), withDoc() && P.document ? 'Checked against ' + P.document.name : '', 'Built ' + ZP.fmtDate(P.builtAt)] });
  const tabs = [{ key: 'overview', label: 'Overview' }].concat(P.sections.map((s) => ({ key: s.key, label: s.tab || s.title, n: s.rows.filter(ZP.shown).length })));
  if (byStage().length) tabs.push({ key: 'stages', label: 'By stage' });
  if (changes().length) tabs.push({ key: 'changes', label: 'Add to your playbook', n: changes().length });
  tabs.push({ key: 'sources', label: 'Sources' });
  ZP.tabs(tabs, show);
}
/* Export: the playbook as a document: cover, contents, then its sections in the page's order. Rules in the shared
   code. A row found in calls is in the file only once one of its suggestions is approved, and then as the approved
   words. A line of the user's document is always in it, word for word. */
function blocks() {
  const ab = (P.product && P.product.about) || {}, br = (P.stage && P.stage.brief) || {}, ok = ZP.sayable();
  const B = ZP.coverBlocks(ZP.named(P.subject), 'Sales playbook', P.company, P.builtAt);
  const entry = (r) => {
    const doc = r.source === 'doc', calls = r.source === 'calls';
    /* A suggestion to remove a line is an instruction to the editor, not a line of the playbook. */
    const kept = Object.assign({}, r, { learning: (r.learning || []).filter((g) => !/remove/i.test(g.action || '')) });
    ZP.SIDES.forEach((k) => { if (r[k]) kept[k] = { learning: (r[k].learning || []).filter((g) => !/remove/i.test(g.action || '')) }; });
    const adds = ZP.approved(kept).map(ok).filter(Boolean), head = doc ? ZP.clean(r.title) : ok(r.title);
    if (!head || (calls && !adds.length)) return null;
    const text = calls ? '' : doc ? ZP.clean(r.text) : ok(r.text);
    return { head, said: (text === head ? [] : doc ? ZP.cells(text) : [text]).concat(ok(r.publicNote)).filter(Boolean), adds, links: ZP.webLinks(r) };
  };
  const about = [], stage = [], said = ok(ab.text);
  if (said) about.push({ k: 'p', t: said });
  ZP.webLinks(ab).forEach((l) => about.push({ k: 'li', t: l.label, url: l.url }));
  ZP.section(B, 'About ' + P.subject.name, about);
  [['Goal', [br.goal]], ['Who joins from the buyer', br.joins], ['What must be true to move on', br.exit], ['Next step to ask for', [br.nextStep]]]
    .forEach((x) => { const t = (x[1] || []).map(ok).filter(Boolean).join('; '); if (t) stage.push({ k: 'li', lead: x[0], t }); });
  ZP.section(B, 'The ' + stageLabel() + ' stage in short', stage);
  P.sections.forEach((s) => ZP.section(B, s.title || s.tab, ZP.docRows(s.rows.filter(ZP.shown), entry, /objection/i.test(s.key) ? ['Objection', 'Answer'] : null)));
  return B;
}
ZP.init({ data: P, render, blocks, title, subject: Object.assign({}, P.subject, { stage: stageLabel() || undefined }) });
</script>
</body>
</html>

```



&nbsp;