A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BATTLE_CARD_TITLE</title>
<meta name="claude:search" content="A competitor battle card built from won, lost and open deals and call transcripts. Shows deal counts, what customers say, how rep responded and what Zime suggests, with learning from wins and learning from losses, call quotes, and approve, reject and edit buttons. Laid out as a four column table per section, like a sales battle card or competitive analysis sheet.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
/* The battle card's own content: document lines, the About block and public source blocks. The theme is in the shared block. */
.dp ul{margin:0;padding-left:18px}.dp b{color:var(--z-ink)}.dp .tw{overflow-x:auto}.dp table{border-collapse:collapse;font-size:12px}.dp th,.dp td{overflow-wrap:normal}.dp th,.dp td{padding:4px 8px;border:1px solid var(--z-line);text-align:left;vertical-align:top}
.dp>*{margin:0 0 6px}.dp>:last-child{margin-bottom:0}
.prof-h{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 12px}.prof-h h3{margin:0}.src-web{display:inline-flex;align-items:center;flex:none;height:20px;padding:0 8px;border:1px solid var(--z-line);border-radius:4px;background:var(--z-soft);color:var(--z-ink);font-size:11px;font-weight:600;line-height:1;white-space:nowrap}
.prof{margin:0 0 16px;padding:20px 24px;border:1px solid var(--z-line);border-radius:10px;font-size:13.5px;color:var(--z-body)}.prof h3{margin:0}.prof p{margin:0 0 14px;line-height:1.55}
.facts{display:grid;grid-template-columns:150px 1fr;margin:0 0 14px;border-top:1px solid var(--z-line)}.facts dt,.facts dd{margin:0;padding:7px 0;border-bottom:1px solid var(--z-line)}.facts dt{color:var(--z-muted)}.facts dd{color:var(--z-ink);overflow-wrap:anywhere}
.news{list-style:none;margin:0;padding:0;border-top:1px solid var(--z-line)}.news li{display:grid;grid-template-columns:110px 1fr;gap:12px;padding:7px 0;border-bottom:1px solid var(--z-line)}.news .nd{color:var(--z-muted);white-space:nowrap}.news .nt{color:var(--z-body)}.news .nt a{margin-left:6px}
.pub{padding:10px 14px;border-bottom:1px solid var(--z-line);font-size:13px;color:var(--z-body)}.pub:last-child{border-bottom:0}.pub>*{margin:0 0 4px}.pub>:last-child{margin-bottom:0}
.rate{display:grid;grid-template-columns:1fr 1fr;gap:8px 12px}.rate b{display:block;margin-bottom:2px;font-size:11px;letter-spacing:.05em;text-transform:uppercase;color:var(--z-muted)}
@@css@@
</style>
</head>
<body>
@@header@@
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>
<script>
// The next line holds the "data" object of the artifact_get answer. The build script puts it in.
const EMB = __CARD__;
@@js@@
/* The battle card's own parts: header text, tabs from the data, overview, document lines, public source blocks, export document. */
const $ = (id) => document.getElementById(id), el = ZP.el, link = ZP.link;
const comp = () => (EMB.subject && EMB.subject.name) || 'Competitor';
const title = () => (EMB.company || 'Our company') + ' vs ' + comp();
/* "<Competitor> strengths and weaknesses" reads "<Competitor>'s ...", also with the competitor's short name. */
const heading = (t) => String(t || '').replace(/^(.+?)\s+(strengths|weaknesses)\b/i, (all, who, word) => (comp().toLowerCase().startsWith(who.toLowerCase()) ? who + (/s$/i.test(who) ? '\u2019' : '\u2019s') + ' ' + word : all));
/* A section with no call evidence and no suggestion on any row is reference text: the four call columns say nothing there. */
const reference = (s) => !!s.layout || s.rows.every((r) => !r.won && !r.lost && !r.open && !(r.learning || []).length);
function tabsOf() {
  const t = [{ key: 'overview', label: 'Overview' }];
  EMB.sections.forEach((s) => {
    const k = s.tabKey || s.key; let x = t.find((y) => y.key === k);
    if (!x) { x = { key: k, label: heading(s.tab || s.title || k), n: 0, secs: [] }; t.push(x); }
    x.n += s.rows.length; x.secs.push(s);
  });
  return t;
}
/* The card file in Zime: its own page when the data carries its address or id, else the Documents list. */
function against(doc) {
  /* The card published in Zime has no file in Documents, so there is nothing to link. */
  if (doc.published) return 'Checked against ' + doc.name;
  const base = String((EMB.links && EMB.links.base) || '').replace(/\/+$/, ''), own = doc.url || (doc.id && base + '/documents/' + encodeURIComponent(doc.id));
  if (own && ZP.safe(own)) return { text: 'Checked against ', label: doc.name, url: own };
  return ZP.safe(base) ? { text: 'Checked against ' + doc.name + ', in ', label: 'Zime Documents', url: base + '/documents' } : 'Checked against ' + doc.name;
}
function head() {
  const c = EMB.closedDeals || {}, r = EMB.range || {};
  /* Line 1: the date range. Line 2: the card file link, then the product and the basis note. No version number. */
  const line2 = [EMB.mode === 'document' && EMB.document && EMB.document.name ? against(EMB.document) : '',
    (c.products || []).length ? 'Product: ' + c.products.join(', ') : '',
    c.basis === 'open' ? 'Built from open early-stage deals. No closed deals with calls name this competitor.' : !(EMB.deals || []).length ? 'Built from public sources only. No deals with calls name this competitor.' : ''].filter(Boolean);
  ZP.head({ eyebrow: 'Battle card \u00B7 ' + comp(), title: title(), noVersion: true,
    sub: ['Deals from ' + ZP.fmtDate(r.from) + ' to ' + ZP.fmtDate(r.to)].concat(line2.length ? ['\n'] : [], line2) });
}
/* The document's own parts for a row: text, label and text, bullet, table. A part that only repeats the row title is left out. */
const partText = (p) => (typeof p === 'string' ? p : p.li || p.t || '');
const plain = (t) => String(t || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const unlead = (text, name) => { const at = text.indexOf(':'); return at > 0 && plain(text.slice(0, at)) === name ? text.slice(at + 1).trim() : text; };
function partsOf(r) {
  const name = plain(r.title);
  return (r.doc || []).map((p) => {
    if (!p || p.tbl) return p;
    if (typeof p === 'string') return unlead(p, name);
    if (p.li) return Object.assign({}, p, { li: unlead(p.li, name) });
    return p.b && plain(p.b) === name ? p.t || '' : p;
  }).filter((p) => p && (p.tbl || (partText(p).trim() && plain(partText(p)) !== name)));
}
function docParts(r) {
  const parts = partsOf(r), w = el('div', 'dp'); let ul = null;
  parts.forEach((p) => {
    if (p.li) { if (!ul) { ul = el('ul'); w.append(ul); } ul.append(el('li', '', p.li)); return; }
    ul = null;
    if (p.tbl) {
      const t = el('table'), tw = el('div', 'tw'), tr = (cells, tag) => { const x = el('tr'); cells.forEach((c) => x.append(el(tag, '', c))); t.append(x); };
      if ((p.tbl.hdr || []).length) tr(p.tbl.hdr, 'th'); (p.tbl.rows || []).forEach((x) => tr(x, 'td')); tw.append(t); w.append(tw);
    } else if (p.b) { const x = el('p'); x.append(el('b', '', p.b + ': '), document.createTextNode(p.t || '')); w.append(x); } else w.append(ZP.clamp(p));
  });
  return parts.length ? w : null;
}
/* Rows of one source each, in their order: a block that holds the card file's rows and rows from calls is two tables,
   so that each table's heading says where its rows come from. */
const bySource = (rows) => [...rows.reduce((m, r) => m.set(r.source === 'doc', (m.get(r.source === 'doc') || []).concat(r)), new Map()).values()];
function grid(rows) {
  const g = ZP.rowGrid(rows);
  rows.forEach((r) => { const p = docParts(r), e = [...g.querySelectorAll('.z-row')].find((x) => x.dataset.id === String(r.id)); if (p && e) e.querySelector('.z-c1').append(p); });
  return g;
}
/* One link per address: two names for the same page stand as one link. */
function linksOf(r) {
  const by = new Map();
  (r.links || []).forEach((l) => { const x = by.get(l.url); if (x) x.push(l.label || 'Source'); else by.set(l.url, [l.label || 'Source']); });
  return [...by].map(([url, names]) => ({ url, label: names.join(' and ') }));
}
/* A block of reference rows (the card file's analyst lines, public pages): no call columns. */
function publicBlock(rows) {
  const b = el('div', 'z-blk'), hd = el('div', 'z-hd');
  hd.append(el('span', '', ZP.cols(rows)[0])); b.append(hd);
  rows.forEach((r) => {
    const e = el('div', 'pub'), p = docParts(r), src = el('div', 'z-links'); e.dataset.id = r.id;
    e.append(el('p', 'z-t', ZP.cap(r.title || '')));
    if (r.ratings) {
      const g = el('div', 'rate');
      [[EMB.company || 'Us', r.ratings.ours], [comp(), r.ratings.theirs]].forEach((x) => { const c = el('div'); c.append(el('b', '', x[0])); if ((x[1] || []).length) x[1].forEach((v) => c.append(el('p', '', v))); else c.append(ZP.na()); g.append(c); });
      e.append(g);
    }
    if (r.text) e.append(el('p', '', r.text)); if (p) e.append(p);
    linksOf(r).forEach((l) => src.append(link(l.label, l.url))); if (src.children.length) e.append(src);
    ZP.learning(e, r.learning);
    b.append(e);
  });
  return b;
}
/* Where "About <competitor>" came from: Zime says it (profileSource). A card read before that field: public pages when it has a public fact. */
const profSrc = (p) => ZP.SRC[EMB.profileSource === 'web' || EMB.profileSource === 'calls' ? EMB.profileSource : p.headquarters || p.ceo || p.size || p.website || (p.products || []).length || (p.news || []).length ? 'web' : 'calls'];
const webAddr = (t) => (/^https?:\/\//i.test(t) ? t.replace(/^http:/i, 'https:') : /^[a-z0-9-]+(\.[a-z0-9-]+)+(\/\S*)?$/i.test(t) ? 'https://' + t : '');
function overview(v) {
  const p = EMB.profile;
  if (!p) { v.append(ZP.reviewBar(), ZP.tiles()); return; }
  const c = el('div', 'prof'), facts = [['Headquarters', p.headquarters], ['CEO', p.ceo], ['Company size', p.size], ['Products', (p.products || []).join(', ')], ['Website', p.website]].filter((x) => x[1]);
  const h = el('div', 'prof-h'); h.append(el('h3', '', 'About ' + comp())); if (profSrc(p)) h.append(el('span', 'src-web', profSrc(p))); c.append(h); if (p.description) c.append(el('p', '', p.description));
  if (facts.length) { const d = el('dl', 'facts'); facts.forEach((x) => { const dd = el('dd'); dd.append(x[0] === 'Website' ? link(x[1], webAddr(x[1])) : document.createTextNode(x[1])); d.append(el('dt', '', x[0]), dd); }); c.append(d); }
  /* News: a dated list, the date in its own column and the text with its source link. */
  if ((p.news || []).length) { const u = el('ul', 'news'); p.news.forEach((n) => { const li = el('li'), body = el('span', 'nt'); li.append(el('span', 'nd', n.date ? ZP.fmtDate(n.date) || n.date : '')); body.append(document.createTextNode(n.text + ' '), link(n.domain || 'Source', n.url)); li.append(body); u.append(li); }); c.append(u); }
  v.append(ZP.reviewBar(), ZP.tiles(), c);
}
function show(key) {
  const v = $('view'), t = tabsOf().find((x) => x.key === key); v.textContent = '';
  if (!t.secs) { overview(v); return; }
  v.append(ZP.needsNote());
  t.secs.forEach((s) => {
    const rows = s.rows.filter(ZP.keep); if (!rows.length) return;
    /* A table carries its source in its heading row, a reference block beside its title. */
    const ref = reference(s);
    v.append(ZP.sectionHead(heading(s.title || s.key), s.rows, ref ? ZP.oneSource(rows) : ''), ...bySource(rows).map(ref ? publicBlock : grid));
  });
  if (!v.querySelector('.z-blk')) v.append(el('p', 'z-note', 'No rows need review.'));
}
function render() { head(); ZP.tabs(tabsOf(), show); }
/* Export: the card written as a competitive analysis: cover, contents, one section per subject. It never holds deal
   names, call quotes or links, deal or follow counts, review status or the writer's verify notes. Of the lines Zime
   suggests only the approved ones go in. Sections are told apart by their block id and by the shape of their rows, so a
   section with any other name is written too: its rows as bullets, or as tables when its rows hold labels or tables. */
const clean = ZP.clean, approved = ZP.approved;
/* A row found in calls is in the file only once one of its suggestions is approved, and then as the approved words. */
/* Findings from calls and notes on the strengths and weaknesses are advice, not the document: they go under Sales tips. */
const inFile = (r) => r.source !== 'calls';
/* A buyer's words are never set as a quote in the file. */
const unquoted = (t) => String(t).replace(/[\u201c"]([^\u201c\u201d"]+)[\u201d"]/g, '$1');
const adds = (r) => (r.source === 'calls' ? [] : approved(r).map(unquoted));
function tipBlocks(B) {
  const body = [];
  EMB.sections.forEach((s) => {
    const rows = s.rows.map((r) => ({ r, t: r.source === 'calls' || strength(s) >= 0 ? approved(r).map(unquoted) : [] })).filter((x) => x.t.length);
    if (!rows.length) return;
    body.push({ k: 'h3', t: strength(s) >= 0 ? comp() + (strength(s) ? ' weaknesses' : ' strengths') : heading(s.title || s.tab || s.key).replace(/\s+to add to your battle card$/i, '') });
    rows.forEach((x) => body.push({ k: 'li', lead: cap1(clean(x.r.title)), t: x.t.join(' '), add: true, links: [], more: [] }));
  });
  ZP.section(B, 'Sales tips', body);
}
const firstWord = (t) => plain(t).split(' ')[0] || '';
const names = (text, who) => { const w = firstWord(who); return !!w && (' ' + plain(text) + ' ').indexOf(' ' + w + ' ') >= 0; };
/* "Palo Alto" and "Palo Alto Networks" name the same side. */
const isName = (label, who) => { const a = plain(label), b = plain(who); return !!a && !!b && (a === b || b.startsWith(a + ' ') || a.startsWith(b + ' ')); };
const sideName = (label) => (isName(label, comp()) ? comp() : EMB.company && isName(label, EMB.company) ? EMB.company : '');
const isMeta = (label) => /^(source|quote)$/i.test(String(label || '').trim());
/* The row's own parts as plain lines. A source stands in brackets after its line, a quote needs no label. */
function linesOfRow(r) {
  const out = [];
  partsOf(r).forEach((p) => {
    if (p.tbl) return;
    if (typeof p === 'string') out.push(clean(p));
    else if (p.li) out.push(clean(p.li));
    else if (/^source$/i.test(p.b || '') && out.length) out[out.length - 1] += ' (' + clean(p.t) + ')';
    else out.push(clean(!p.b || /^quote$/i.test(p.b) ? p.t : p.b + ': ' + p.t));
  });
  return out.filter(Boolean);
}
/* A long title that runs into the document's first line is one sentence cut in two. */
const runOn = (r, lines) => lines.length > 0 && /^[a-z]/.test(lines[0]) && String(r.title || '').length > 45;
/* What one row says: {head, body}. */
function told(r) {
  const head = clean(r.title);
  if (r.source === 'calls') return { head: cap1(head), body: approved(r).join(' ') };
  const lines = linesOfRow(r);
  if (runOn(r, lines)) return { head: '', body: [head].concat(clean(r.text), lines).filter(Boolean).join(' ') };
  let body = [clean(r.text)].concat(lines).filter(Boolean).join(' ');
  if (head && plain(body) === plain(head)) body = '';
  else if (head && body.toLowerCase().startsWith(head.toLowerCase())) body = body.slice(head.length).replace(/^\s*(provides:|[:\-\u2013])?\s*/, '');
  return { head, body };
}
const cap1 = (t) => (t ? ZP.cap(t) : t);
const extra = (r) => adds(r).map((t) => ({ t, add: true }));
const part = (t, b, add) => (t ? [{ t, b, add }] : []);
const webOf = (r) => linksOf(r).filter((l, i, all) => ZP.safe(l.url) && all.findIndex((x) => x.label === l.label) === i);
const linkParts = (r) => webOf(r).map((l) => ({ t: l.label, url: l.url }));
const bullet = (r) => {
  const x = told(r);
  return { k: 'li', lead: x.body ? x.head : '', t: x.body || x.head, add: r.source === 'calls', links: webOf(r), more: adds(r) };
};
/* A row with a table of its own: its name, the table, then the rest of its lines. */
function tableRow(B, r) {
  const tables = partsOf(r).filter((p) => p.tbl).map((p) => p.tbl);
  B.push({ k: 'h3', t: clean(r.title).replace(/:$/, '') });
  tables.forEach((t) => {
    const head = (t.hdr || []).map(clean), rows = (t.rows || []).map((x) => x.map(clean)), n = Math.max(head.length, ...rows.map((x) => x.length), 1);
    const wide = (x) => Array.from({ length: n }, (y, i) => x[i] || '');
    B.push({ k: 'table', head: wide(head), w: Array.from({ length: n }, (y, i) => (n === 1 ? 100 : i ? 50 / (n - 1) : 50)), rows: rows.map(wide) });
  });
  partsOf(r).forEach((p) => {
    if (p.tbl) return;
    if (p.b && /^source$/i.test(p.b)) B.push({ k: 'p', t: 'Source: ' + clean(p.t) });
    else B.push({ k: 'li', t: clean(typeof p === 'string' ? p : p.li || (p.b ? p.b + ': ' + p.t : p.t)), links: [], more: [] });
  });
  webOf(r).forEach((l) => B.push({ k: 'li', t: l.label, url: l.url }));
  if (r.text) B.push({ k: 'p', t: clean(r.text) });
  adds(r).forEach((t) => B.push({ k: 'li', t, links: [], more: [] }));
}
const labelsOf = (r) => partsOf(r).filter((p) => p.b && !p.tbl && !isMeta(p.b)).map((p) => sideName(p.b) || clean(p.b));
/* Rows with labelled parts as one table: a column per label. Bullets and unlabelled lines join the last column. */
function labelled(B, rows, first, cols) {
  const table = rows.map((r) => {
    const cells = cols.map(() => []), rest = [];
    partsOf(r).forEach((p) => {
      if (p.tbl) return;
      if (p.b && !isMeta(p.b)) cells[cols.indexOf(sideName(p.b) || clean(p.b))].push({ t: clean(p.t) });
      else if (p.b && /^source$/i.test(p.b)) rest.push({ t: 'Source: ' + clean(p.t) });
      else rest.push({ t: clean(typeof p === 'string' ? p : p.li || p.t) });
    });
    cells[cols.length - 1].push(...rest, ...(r.text ? [{ t: clean(r.text) }] : []), ...linkParts(r), ...extra(r));
    return [[{ t: clean(r.title), b: true }]].concat(cells.map((c) => (c.length ? c : [{ t: 'N/A' }])));
  });
  const firstW = cols.length > 1 ? 22 : 30, shares = cols.map((c, i) => (cols.length > 1 && i === cols.length - 1 && !sideName(c) ? 1.6 : 1)), sum = shares.reduce((a, b) => a + b, 0);
  B.push({ k: 'table', head: [first].concat(cols), w: [firstW].concat(shares.map((x) => (100 - firstW) * x / sum)), rows: table });
}
/* The rows of one subject: rows with their own table, rows with labels, rows that set the two companies side by side,
   ratings, and the rest as bullets. role names the first column and says when two plain lines are the two sides. */
function writeRows(B, rows, role) {
  const us = EMB.company || 'Us', them = comp(), own = [], rated = [], sides = [], tagged = [], rest = [];
  /* In a comparison the first plain line is about the competitor and the second about us, unless the lines say otherwise. */
  const two = (r) => role === 'diff' && r.source !== 'calls' && !partsOf(r).some((p) => p.tbl || p.b) && linesOfRow(r).length > 1;
  const paired = rows.filter(two).length * 2 >= rows.length;
  rows.forEach((r) => {
    const l = r.source === 'calls' ? [] : labelsOf(r);
    if (r.ratings) rated.push(r);
    else if (r.source !== 'calls' && partsOf(r).some((p) => p.tbl)) own.push(r);
    else if (l.length && l.every((x) => x === us || x === them)) sides.push(r);
    else if (l.length) tagged.push(r);
    else rest.push(r);
  });
  const cols = [...new Set(tagged.flatMap(labelsOf))];
  /* Labels that differ from row to row make no table. */
  if (cols.length > 4) rest.push(...tagged.splice(0));
  if (tagged.length) labelled(B, tagged, role === 'objections' ? 'Objection' : role === 'issues' ? 'Issue' : role === 'diff' ? 'Area' : 'Item', cols);
  if (sides.length) {
    if (tagged.length && role === 'issues') B.push({ k: 'h3', t: 'Feature comparison' });
    labelled(B, sides, role === 'issues' ? 'Feature' : 'Area', [them, us]);
  }
  if (role === 'diff' && paired) {
    const table = rest.filter(inFile);
    if (table.length) {
      B.push({ k: 'table', head: ['Area', them, us], w: [22, 39, 39], rows: table.map((r) => {
        const x = told(r), lines = r.source === 'calls' ? [] : linesOfRow(r);
        let a = lines[0] || '', b = lines.slice(1).join(' ');
        if (lines.length > 1 && names(a, us) && !names(a, them) && names(b, them)) [a, b] = [b, a];
        if (lines.length < 2) { a = ''; b = x.body; }
        return [[{ t: x.head, b: true }], part(a || 'N/A'), part(b || 'N/A', false, r.source === 'calls').concat(r.text ? part(clean(r.text)) : [], linkParts(r), extra(r))];
      }) });
    }
  } else rest.filter(inFile).forEach((r) => B.push(bullet(r)));
  own.forEach((r) => tableRow(B, r));
  if (rated.length) {
    const theirs = (v) => part((v || []).map(clean).join(', ') || 'N/A');
    B.push({ k: 'h3', t: 'Ratings on public review sites' });
    B.push({ k: 'table', head: ['Site', us, them], w: [24, 38, 38], rows: rated.map((r) => [[{ t: clean(r.title), b: true }].concat(linkParts(r)), theirs(r.ratings.ours), theirs(r.ratings.theirs).concat(extra(r))]) });
  }
}
/* The subjects, in the order of the document. A section whose block id is none of these is its own subject, at the end. */
const ROLES = [
  ['diff', /^(diff|differentiators?|why)(_|$)/, () => 'Where ' + (EMB.company || 'we') + (EMB.company ? ' differentiates' : ' differentiate')],
  ['offense', /^offen[sc]e(_|$)/, () => 'Messaging on the offense'],
  ['defense', /^defen[sc]e(_|$)/, () => 'Messaging on the defense'],
  ['objections', /^objections?(_|$)/, () => 'Objection handling'],
  ['issues', /^(issues|features?)(_|$)/, () => 'Product issues and features'],
  ['analyst', /^(web_)?analyst(_|$)/, () => 'Analyst perspective'],
  ['customer', /^(web_(ratings|reviews)|cust|customer)(_|$)/, () => 'Customer perspective'],
];
const blockId = (s) => String(s.key || '').toLowerCase().replace(/[^a-z0-9]+/g, '_');
const strength = (s) => (/^strengths?(_|$)/.test(blockId(s)) ? 0 : /^weakness(es)?(_|$)/.test(blockId(s)) ? 1 : -1);
function overviewBlocks(B) {
  const p = EMB.profile || {};
  const columns = [0, 1].map((i) => EMB.sections.filter((s) => strength(s) === i).flatMap((s) => s.rows).filter(inFile));
  const facts = [['Headquarters', p.headquarters], ['CEO', p.ceo], ['Company size', p.size], ['Products', (p.products || []).join(', ')], ['Website', p.website]].filter((x) => x[1]);
  if (!p.description && !facts.length && !columns[0].length && !columns[1].length) return;
  B.push({ k: 'h2', t: 'Overview' });
  if (p.description) B.push({ k: 'p', t: clean(p.description) });
  facts.forEach((x) => B.push({ k: 'li', lead: x[0], t: clean(x[1]), url: x[0] === 'Website' ? webAddr(x[1]) : undefined }));
  const used = [0, 1].filter((i) => columns[i].length);
  if (!used.length) return;
  const cell = (r) => {
    if (!r) return [];
    const x = told(r), tables = partsOf(r).filter((q) => q.tbl).flatMap((q) => [q.tbl.hdr || []].concat(q.tbl.rows || []).map((y) => y.map(clean).join(' | ')));
    return part(x.head, true).concat(part(x.body), tables.map((t) => ({ t })), linkParts(r));
  };
  const table = (which) => B.push({ k: 'table', head: which.map((i) => comp() + (i ? ' weaknesses' : ' strengths')), w: which.map(() => 100 / which.length), rows: Array.from({ length: Math.max(...which.map((i) => columns[i].length)) }, (x, n) => which.map((i) => cell(columns[i][n]))) });
  /* Lists of very different length are written one after the other, so that no column stands half empty. */
  if (used.length === 2 && Math.abs(columns[0].length - columns[1].length) >= 3) used.forEach((i) => table([i]));
  else table(used);
}
function blocks() {
  const p = EMB.profile || {};
  const B = ZP.coverBlocks(comp(), 'Competitive analysis', EMB.company, EMB.builtAt);
  overviewBlocks(B);
  if ((p.news || []).length) {
    B.push({ k: 'h2', t: 'Recent announcements' });
    p.news.forEach((n) => B.push({ k: 'li', t: clean(n.text), links: ZP.safe(n.url) ? [{ label: n.domain || 'Source', url: n.url }] : [], more: [] }));
  }
  const groups = ROLES.map((r) => ({ role: r[0], title: r[2](), secs: [] }));
  EMB.sections.filter((s) => strength(s) < 0).forEach((s) => {
    const i = ROLES.findIndex((r) => r[1].test(blockId(s)));
    if (i >= 0) { groups[i].secs.push(s); return; }
    const title = heading(s.title || s.tab || s.key); let g = groups.find((x) => !x.role && x.title === title);
    if (!g) { g = { role: '', title, secs: [] }; groups.push(g); }
    g.secs.push(s);
  });
  groups.forEach((g) => {
    const body = [];
    /* Sections read as one list, so that rows of one shape share a table. Where a second kind of section follows, such as
       "Why us" or the ratings after the quotes, it has its own heading. */
    if (g.role === 'customer') {
      writeRows(body, g.secs.flatMap((s) => s.rows).filter((r) => r.ratings), g.role);
      const said = g.secs.flatMap((s) => s.rows).filter((r) => !r.ratings && inFile(r));
      if (said.length) { body.push({ k: 'h3', t: 'What reviewers say about ' + comp() }); writeRows(body, said, g.role); }
    } else if (g.role === 'diff') {
      g.secs.forEach((s) => {
        const at = body.length;
        writeRows(body, s.rows.filter(inFile), g.role);
        if (at && body.length > at) body.splice(at, 0, { k: 'h3', t: heading(s.title || s.tab) });
      });
    } else writeRows(body, g.secs.flatMap((s) => s.rows).filter(inFile), g.role);
    ZP.section(B, g.title, body);
  });
  tipBlocks(B);
  return B;
}
ZP.init({ data: EMB, render, blocks, title: () => title() + ' battle card' });
</script>
</body>
</html>

```



&nbsp;