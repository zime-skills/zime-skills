A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="claude:search" content="A seller learning path for one competitor, product or topic, built from real call transcripts and deals: objections, what buyers say, where we win and where we lose with learning from wins and losses, call moments to watch, discovery questions, a 30-day path, role plays, a quiz and a manager view. Dark header and hero, white content.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
/* The learning path's own content: deal cards, quote boxes, the path tasks, the quiz and the manager table. The theme is in the shared block. */
.card{background:var(--z-soft);border:1px solid var(--z-line);border-radius:10px;padding:18px 20px;margin-bottom:14px}.card>*{margin:0 0 8px}.card>:last-child{margin-bottom:0}.card ul{margin:0 0 12px;padding-left:18px;color:var(--z-body)}
.lab{display:block;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--z-muted)}
.field{width:100%;padding:8px 12px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit}
.z-btn.lg{min-height:34px;padding:0 14px;font-size:13.5px}
.deals{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px;margin-bottom:12px}
.deal{display:flex;flex-direction:column;gap:8px;border:1px solid var(--z-line);border-radius:10px;padding:16px 18px;font-size:13px}
.deal>*{margin:0}.deal .meta{font-size:12px;color:var(--z-muted)}.deal .z-list{max-height:240px;overflow:auto}.deal .go{margin-top:auto;padding-top:4px}
.pair{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;margin-bottom:20px}.card .pair{margin-bottom:8px}@media(max-width:760px){.pair{grid-template-columns:1fr}}
.qb{background:var(--z-bg);border:1px solid var(--z-line);border-radius:8px;padding:12px 14px;font-size:13px}.qb.coach{border-style:dashed}.qb .lab{margin:0 0 8px}.qb .z-q{margin:0}
.rows{border-top:1px solid var(--z-line);list-style:none;margin:0 0 20px;padding:0;font-size:13px}.rows li{padding:12px 0;border-bottom:1px solid var(--z-line);color:var(--z-body)}.rows li b{color:var(--z-ink);font-weight:600}
ol.dq{margin:0 0 20px;padding-left:20px;color:var(--z-body)}ol.dq li{margin:6px 0}
.pbar{height:8px;border-radius:99px;background:var(--z-line);overflow:hidden;margin:6px 0 12px}.pbar i{display:block;height:100%;background:var(--z-win);width:0;transition:width .4s}
.task{display:grid;grid-template-columns:24px minmax(0,1fr) auto;gap:12px;padding:12px 0;border-bottom:1px solid var(--z-line);align-items:start}
.task input[type=checkbox]{width:16px;height:16px;margin-top:3px;accent-color:#161714}.task label{display:block;font-weight:500}.task small{display:block;color:var(--z-muted);font-size:12.5px}
.due{font-size:12px;color:var(--z-muted);white-space:nowrap}.task .sub{grid-column:2/4}.ctl{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:8px}.ctl .z-note{margin:0}
fieldset{min-width:0}legend{float:left;width:100%;padding:0;font-weight:600;color:var(--z-ink)}legend+*{clear:both}.opt{display:flex;gap:10px;align-items:flex-start;padding:4px 0;color:var(--z-body)}.opt input{margin-top:4px;accent-color:#161714}
.scroll{overflow-x:auto;margin-bottom:20px}.scroll table{border-collapse:collapse;width:100%;font-size:13px}.scroll th,.scroll td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-bottom:1px solid var(--z-line)}.scroll th{font-weight:600;white-space:nowrap}.scroll td{color:var(--z-body)}td.nw{white-space:nowrap}.ok{color:var(--z-win);font-weight:600}
@media (prefers-reduced-motion:reduce){.pbar i{transition:none}}
@@css@@
</style>
</head>
<body>
@@header@@
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>
<script>
@@js@@
const EMB = __DATA__;
const $ = (id) => document.getElementById(id), el = ZP.el;
const SIDES = ZP.SIDES, LAB = { customer: 'Buyer', rep: 'Rep', coach: 'Coaching' };
const plural = ZP.plural, cap = ZP.cap, safe = ZP.safe, btn = ZP.btn, out = ZP.link, head = ZP.sectionHead;
const list = (v) => (Array.isArray(v) ? v : []);

/* Every name on the page comes from here: page title, publish title, Ask prompt, refresh line, Sources text.
   The seller is the company in the data. A competitor reads "<company> vs <name>"; a product or a topic has no "vs". */
function names() {
  const s = EMB.subject || {}, name = s.name ? ZP.named(s) : '', c = EMB.company || '';
  const title = (s.type === 'competitor' && c ? c + ' vs ' + name : name) + ' learning path';
  return { name, title,
    seller: c ? 'a seller at ' + c : 'a seller',
    about: s.type === 'competitor' ? 'deals where ' + name + ' is the competitor' : s.type === 'product' ? name + ' deals' : ZP.LENS.indexOf(s.type) >= 0 ? 'calls for the ' + name : 'calls about ' + name };
}

/* Counts are worked out from what the page shows, never stored. */
const dealOf = (id) => list(EMB.deals).find((d) => d.id === id);
function quotes() {
  const all = [], seen = new Set();
  const add = (q) => { if (!q || !q.text) return; const k = q.callUrl + '|' + q.sec + '|' + q.text; if (!seen.has(k)) { seen.add(k); all.push(q); } };
  EMB.sections.forEach((s) => s.rows.forEach((r) => SIDES.forEach((k) => list(r[k] && r[k].quotes).forEach((q) => { add(q); if (q.reply && q.reply.text) add(ZP.replyOf(q)); }))));
  list(EMB.clips).forEach((c) => { add(c.buyer); add(c.rep); });
  list(EMB.coach).forEach((q) => add(q));
  list(EMB.scenarios).forEach((s) => list(s[4]).forEach((q) => add(q)));
  return all;
}
function calls() {
  const by = {};
  quotes().forEach((q) => { const c = by[q.callUrl] || (by[q.callUrl] = { url: q.callUrl, title: '', date: q.date || '', dealId: q.dealId, internal: q.callType === 'internal', qs: [] }); c.qs.push(q); if (!c.title && q.call) c.title = q.call; });
  return Object.values(by).sort((a, b) => (a.date < b.date ? -1 : 1));
}
/* The call opens 5 seconds before the quote, so the lead-in is heard: the same rule as the shared call link. */
const qUrl = (q) => q.callUrl + (q.sec == null ? '' : (String(q.callUrl).indexOf('?') < 0 ? '?' : '&') + 't=' + Math.max(0, q.sec - 5));
const qItem = (q) => ({ t: '\u201C' + q.text + '\u201D', url: qUrl(q), sub: [q.speaker, ZP.fmtDate(q.date), q.sec == null ? '' : 'Call at ' + ZP.clock(q.sec)].filter(Boolean).join(' \u00B7 ') });
const qbox = (q) => { const b = el('div', 'qb ' + (q.role || '')); b.append(el('span', 'lab', LAB[q.role] || ''), ZP.quote(q, true)); return b; };
const pairs = (v, lst) => { lst.forEach(([lead, text]) => { const li = el('li'); li.append(el('b', '', lead + ' '), document.createTextNode(text)); v.append(li); }); return v; };
function scope() {
  const r = EMB.range || {}, f = EMB.filter || {}, o = list(f.outcomes), st = list(f.stages);
  return 'Built from ' + (o.length ? o.join(', ').replace(/, ([^,]*)$/, ' and $1') : 'all') + ' deals, ' + ZP.fmtDate(r.from) + ' to ' + ZP.fmtDate(r.to) + ', ' + (st.length ? 'stage at call time: ' + st.join(', ') : 'any stage') + '.'
    + (EMB.subject.type === 'topic' ? ' Zime has no tag for a topic in call data, so the counts cover only the deals whose calls were read.' : '')
    + (EMB.mode === 'document' && EMB.document && EMB.document.name ? ' Checked against ' + EMB.document.name + '.' : '');
}

/* Tabs come from the data: Deals, one tab per section, then the course tabs. */
const FIXED = { watch: 'Watch', discovery: 'Discovery', path: '30-day path', practice: 'Practice', quiz: 'Quiz', ask: 'Ask', manager: 'Manager view', sources: 'Sources' };
function tabs() {
  const skip = { watch: !list(EMB.clips).length, practice: !list(EMB.scenarios).length, discovery: !list(EMB.discovery).length && !list(EMB.coach).length, path: !list(EMB.path).length, quiz: !list(EMB.quiz).length };
  return [{ key: 'deals', label: 'Deals', n: list(EMB.deals).length }].concat(
    EMB.sections.map((s) => ({ key: s.key, label: s.tab || s.title, n: s.rows.filter(ZP.shown).length })),
    Object.keys(FIXED).filter((k) => !skip[k]).map((k) => ({ key: k, label: FIXED[k] })));
}

/* A table column that is empty in every row is left out. */
function dropEmpty(tb) {
  const rows = [...tb.rows];
  for (let i = rows[0].cells.length - 1; i >= 0 && rows.length > 1; i -= 1) if (rows.slice(1).every((r) => /^(N\/A)?$/.test(r.cells[i].textContent.trim()))) rows.forEach((r) => r.cells[i].remove());
}

const DRAW = {
  deals(v) {
    const d = list(EMB.deals), g = el('div', 'deals'), all = quotes(), of = (x) => all.filter((q) => q.dealId === x.id), bare = d.filter((x) => !of(x).length);
    v.append(ZP.tiles(), head('Deals'), el('p', 'z-note', scope()));
    /* A card is drawn for a deal that has a quote on the page. The others are listed under the cards. */
    d.filter((x) => of(x).length).forEach((x) => {
      const c = el('div', 'deal'), top = el('div', 'z-mr'), cnt = el('div', 'z-mr'), qs = of(x);
      const meta = [x.close ? (x.outcome === 'open' ? 'Close date ' : 'Closed ') + ZP.fmtDate(x.close) : '', x.outcome === 'open' ? x.stage : '', x.amount, x.owner].filter(Boolean).join(' \u00B7 ');
      top.append(ZP.chip(x.outcome)); cnt.append(ZP.evidenceButton({ title: x.name, ids: [x.id] })); c.append(top, el('h3', '', x.name));
      if (meta) c.append(el('div', 'meta', meta));
      if (x.reason) c.append(el('p', '', 'Recorded reason: ' + x.reason));
      if (x.story) c.append(el('p', '', x.story));
      c.append(cnt);
      if (safe(x.url)) { const p = el('div', 'go'); p.append(out('Open deal in Zime', x.url)); c.append(p); }
      g.append(c);
    });
    if (g.children.length) v.append(g); else if (!bare.length) v.append(ZP.na());
    if (bare.length) { const np = el('p', 'z-note'); np.append(ZP.dealCount(bare.length, 'deal', 'Deals with no evidence', bare.map((x) => x.id)), ' with no evidence from ' + (bare.length === 1 ? 'its' : 'their') + ' calls:'); v.append(np, ZP.dealList(ZP.dealItems(bare.map((x) => x.id)))); }
  },
  watch(v) {
    v.append(head('Watch'));
    list(EMB.clips).forEach((c) => { const card = el('div', 'card'), p = el('div', 'pair'); p.append(qbox(c.buyer), qbox(c.rep)); card.append(el('h3', '', c.title)); if (c.line) card.append(el('p', '', c.line)); card.append(p); v.append(card); });
  },
  discovery(v) {
    const ol = el('ol', 'dq'), p = el('div', 'pair');
    list(EMB.discovery).forEach((t) => ol.append(el('li', '', t))); list(EMB.coach).forEach((q) => p.append(qbox(q)));
    v.append(head('Discovery questions'), ol.children.length ? ol : ZP.na(), head('Coaching'), p.children.length ? p : ZP.na());
  },
  path(v) {
    const ctl = el('div', 'ctl'), lab = el('label', '', 'Start date'), start = el('input', 'field'), note = el('span', 'z-note', savedNote), pct = el('p'), bar = el('div', 'pbar'), fill = el('i');
    const setBar = () => { const p = pctOf(state, me); pct.textContent = p + '% of your path is complete' + (me && signed[me] ? '. Signed off by your manager.' : '.'); fill.style.width = p + '%'; };
    start.type = 'date'; start.id = 'start'; start.style.width = 'auto'; start.value = state.start; lab.htmlFor = 'start'; note.id = 'saved'; pct.setAttribute('aria-live', 'polite');
    start.onchange = () => { if (start.value) { state.start = start.value; save(); paint('path'); } };
    bar.append(fill); ctl.append(lab, start, note); v.append(head('Your 30-day path'), ctl, pct, bar);
    list(EMB.path).forEach((ph) => { v.append(head(ph.title)); list(ph.tasks).forEach((t) => {
      const id = t.id, row = el('div', 'task'), c = el('input'), body = el('div'), l = el('label', '', t.title);
      c.type = 'checkbox'; c.id = 'c-' + id; c.checked = isDone(state, id, me); c.disabled = !ready || id === 'qz' || id === 'so'; l.htmlFor = c.id;
      c.onchange = () => { state.done[id] = c.checked; setBar(); save(); };
      body.append(l, el('small', '', t.hint || ''));
      if (safe(t.url)) body.append(out('Open the recording', t.url)); else if (t.tab && tabs().some((x) => x.key === t.tab && x.n !== 0)) { const a = el('a', '', 'Open'); a.href = '#' + t.tab; body.append(a); }
      row.append(c, body, el('span', 'due', due(t.day)));
      if (t.assignment) { const s = el('div', 'sub'), i = el('input', 'field'), m = el('small', 'z-note'); i.type = 'url'; i.disabled = !ready; i.value = state.links[id] || ''; i.placeholder = 'https:// link to your doc'; i.setAttribute('aria-label', 'Link for ' + t.title);
        i.onchange = () => { const x = i.value.trim(); if (x && !safe(x)) { m.textContent = 'Use a link that starts with https://'; return; } m.textContent = ''; state.links[id] = x; save(); }; s.append(i, m); row.append(s); }
      v.append(row); }); });
    setBar();
  },
  practice(v) {
    v.append(head('Role plays'));
    list(EMB.scenarios).forEach((s) => {
      const c = el('div', 'card'), url = plays[s[0]], ul = el('ul'), g = el('div', 'pair'); c.append(el('h3', '', s[1]), el('p', '', s[2]));
      list(s[3]).forEach((x) => ul.append(el('li', '', x))); list(s[4]).forEach((q) => g.append(qbox(q))); c.append(el('span', 'lab', 'Good looks like'), ul, g);
      c.append(safe(url) ? out('Open Zime role play', url) : el('p', 'z-note', 'Zime role play link not added yet.'));
      if (mgr && db) { const f = el('div', 'ctl'), i = el('input', 'field'), m = el('span', 'z-note'); i.type = 'url'; i.style.flex = '1'; i.value = url || ''; i.placeholder = 'https:// Zime role play link'; i.setAttribute('aria-label', 'Role play link for ' + s[1]);
        f.append(i, btn('Save link', 'lg', () => { const x = i.value.trim(); if (x && !safe(x)) { m.textContent = 'Use a link that starts with https://'; return; } const n = Object.assign({}, plays); n[s[0]] = x; db.doc('config/roleplays').set(n).catch(() => { m.textContent = 'Your changes were not saved. Try again.'; }); }), m); c.append(f); }
      v.append(c);
    });
  },
  /* Quiz: the options are shuffled for each attempt. The radio value is the option's place in the data, so the score needs no map back. */
  quiz(v, retake) {
    const QZ = list(EMB.quiz), last = state.tries[state.tries.length - 1], f = el('form');
    v.append(head('Quiz: ' + names().name), el('p', 'z-note', 'Questions and one short answer, all from the calls in this path. Your answers are saved with your progress, and the page owner and editors can see them.'));
    if (last && !retake) {
      v.append(el('p', '', 'You scored ' + score(last.a) + ' out of ' + QZ.length + '.'));
      QZ.forEach((q, i) => { if (last.a[i] !== q[2]) { const c = el('div', 'card'); c.append(el('h3', '', (i + 1) + '. ' + q[0]), el('p', '', 'Right answer: ' + q[1][q[2]])); v.append(c); } });
      v.append(btn('Take it again', 'lg', () => { v.textContent = ''; DRAW.quiz(v, true); })); return;
    }
    const order = QZ.map((q) => shuffle(q[1].length));
    QZ.forEach((q, i) => { const s = el('fieldset', 'card'); s.append(el('legend', '', (i + 1) + '. ' + q[0]));
      order[i].forEach((j) => { const l = el('label', 'opt'), x = el('input'); x.type = 'radio'; x.name = 'z' + i; x.value = j; x.required = true; l.append(x, el('span', '', q[1][j])); s.append(l); }); f.append(s); });
    const s = el('div', 'card'), l = el('label', '', EMB.quizPrompt || ''), t = el('textarea', 'field'), b = el('button', 'z-btn pri lg', 'Submit answers');
    t.id = 'zt'; l.htmlFor = 'zt'; l.style.fontWeight = '600'; t.rows = 4; t.required = true; t.maxLength = 1000; s.append(l, t); b.disabled = !ready; f.append(s, b);
    f.onsubmit = (e) => { e.preventDefault(); if (!ready) return;
      const a = QZ.map((q, i) => Number(f.querySelector('input[name="z' + i + '"]:checked').value));
      state.tries = state.tries.concat({ at: new Date().toISOString(), a, o: order.map((x) => x.join('')), text: t.value.trim() }).slice(-10); state.done.qz = true; save(); paint('quiz'); window.scrollTo(0, $('z-nav').getBoundingClientRect().top + window.scrollY); };
    v.append(f);
  },
  ask(v) {
    const n = names(), q = el('textarea', 'field'), ans = el('div', 'card'), lab = el('label', 'z-note', 'Your question'), p = el('p');
    v.append(head('Ask about ' + n.name), el('p', '', 'Claude answers only from the evidence and deals in this path, and names the call it used. Check anything important before you use it on a call.'));
    if (!sample) { v.append(el('p', 'z-note', 'Asking works when this page is open in Claude and you are signed in.')); return; }
    q.id = 'q'; q.rows = 3; q.placeholder = EMB.askPlaceholder || ''; lab.htmlFor = 'q'; ans.hidden = true; ans.style.whiteSpace = 'pre-wrap';
    const go = btn('Ask Claude', 'pri lg', () => { const x = q.value.trim(); if (!x) return; go.disabled = true; ans.hidden = false; ans.textContent = 'Thinking...';
      const facts = JSON.stringify({ deals: EMB.deals, sections: EMB.sections, clips: EMB.clips, coach: EMB.coach });
      sample('You coach ' + n.seller + ' on ' + n.about + '. Answer in under 150 words using only the DATA. Quote buyers or reps word for word when useful and name the call (deal and date) you used. Do not invent results, prices or loss reasons; say when the data does not cover it. No dashes.\nDATA:\n' + facts + '\nQUESTION: ' + x, { onText: (r) => { ans.textContent = r.text; } })
        .then((r) => { ans.textContent = r.text; }, (e) => { ans.textContent = e && e.code === 'not_granted' ? 'Asking is not allowed for this page.' : 'Claude could not answer just now. Try again in a minute.'; }).then(() => { go.disabled = false; }); });
    p.append(go); v.append(lab, q, p, ans);
  },
  manager(v) {
    const box = el('div'), QZ = list(EMB.quiz), all = tasksAll();
    v.append(head('Team progress'), el('p', '', 'Visible to the page owner and editors. Sign off once you have heard a rep run the discovery questions and handle two objections.'), box);
    if (!db) { box.append(el('p', 'z-note', 'Team progress appears when reps open this page in Claude and are signed in.')); return; }
    if (!mgr) { box.append(el('p', 'z-note', 'Only the page owner and editors can see team progress.')); return; }
    if (!team.length) { box.append(el('p', 'z-note', 'No rep has saved progress yet. Share the page, and reps will appear here.')); return; }
    Promise.resolve(user.profiles(team.map((r) => r.id))).then((ps) => {
      const w = el('div', 'scroll'), tb = el('table'), hr = el('tr'); box.textContent = '';
      ['Rep', 'Progress', 'Quiz', 'Written answer', 'Assignments', 'Sign-off'].forEach((h) => hr.append(el('th', '', h))); tb.append(hr);
      team.forEach((r) => { const d = r.d, tr = el('tr'), tries = list(d.tries), lt = tries[tries.length - 1], ac = el('td'), sc = el('td'), on = !!signed[r.id];
        tr.append(el('td', '', (ps[r.id] && ps[r.id].name) || 'Someone'), el('td', 'nw', pctOf(d, r.id) + '%'), el('td', 'nw', lt && Array.isArray(lt.a) ? score(lt.a) + ' of ' + QZ.length : 'Not taken'), el('td', '', lt ? String(lt.text || '') : ''));
        all.filter((t) => t.assignment).forEach((t) => { const u = d.links && d.links[t.id]; if (safe(u)) ac.append(out(t.title, u), el('br')); }); if (!ac.childNodes.length) ac.append(ZP.na()); tr.append(ac);
        if (on) sc.append(el('p', 'ok', 'Signed off'));
        sc.append(btn(on ? 'Remove sign-off' : 'Sign off', 'sm', () => { const ref = db.doc('signoffs/' + r.id); (on ? ref.delete() : ref.set({ at: new Date().toISOString() })).catch(() => { sc.append(el('p', 'z-note', 'Your changes were not saved. Try again.')); }); }));
        tr.append(sc); tb.append(tr); });
      w.append(tb); dropEmpty(tb); box.append(w);
    });
  },
  sources(v) {
    const cs = calls(), n = names(), tb = el('table'), hr = el('tr'), w = el('div', 'scroll'), pub = el('ul', 'rows'), seen = {};
    v.append(head('Sources'), el('p', '', (cs.length ? plural(cs.length, 'recorded call') + ' between ' + ZP.fmtDate(cs[0].date) + ' and ' + ZP.fmtDate(cs[cs.length - 1].date) + ', read from Zime for the ' + n.title + '. ' : 'No recorded call is quoted in this path. ')
      + 'Built ' + ZP.fmtDate(EMB.builtAt) + '. ' + scope() + ' Evidence is word for word from transcripts, including transcription errors. [...] marks text left out.'));
    ['Date', 'Call', 'Deal', 'Outcome', 'Evidence', ''].forEach((h) => hr.append(el('th', '', h))); tb.append(hr);
    cs.forEach((c) => { const d = dealOf(c.dealId), tr = el('tr'), td = [el('td', 'nw', ZP.fmtDate(c.date)), el('td', '', c.title || 'Call'), el('td'), el('td', 'nw'), el('td', 'nw'), el('td', 'nw')];
      td[2].append(d ? (safe(d.url) ? out(d.name, d.url) : d.name) : c.internal ? 'Internal' : ZP.na()); td[3].append(d ? ZP.chip(d.outcome) : c.internal ? 'Internal coaching' : ZP.na());
      td[4].append(ZP.evidenceButton({ title: c.title || 'Call', ids: d ? [d.id] : [], url: c.url, internal: c.internal })); td[5].append(out('Play call', c.url)); td.forEach((x) => tr.append(x)); tb.append(tr); });
    w.append(tb); dropEmpty(tb); if (cs.length) v.append(w);
    EMB.sections.forEach((s) => s.rows.forEach((r) => list(r.links).forEach((l) => { if (safe(l.url) && !seen[l.url]) { seen[l.url] = 1; const li = el('li'); li.append(out(l.label || l.url.split('/')[2], l.url), document.createTextNode(' used in "' + r.title + '"')); pub.append(li); } })));
    if (pub.children.length) v.append(head('Public pages'), pub);
    const checks = list(EMB.checks).map((c) => [ZP.reader(c[0]), ZP.reader(c[1])]).filter((c) => c[0] && c[1]);
    if (checks.length) v.append(head('Checks'), pairs(el('ul', 'rows'), checks));
  },
};
function section(v, s) {
  const need = { win: 'won', lose: 'lost' }[s.key];
  const rows = s.rows.filter(ZP.shown);
  v.append(head(s.title || s.tab, s.rows));
  if (rows.length) v.append(ZP.rowGrid(rows));
  else v.append(need && !list(EMB.deals).some((d) => d.outcome === need) ? el('p', 'z-note', 'This build has no ' + need + ' deals.') : ZP.na());
}
/* The four tabs a person types or ticks in are not redrawn by a background sync, only when their own data changes. */
const KEEP = ['path', 'practice', 'quiz', 'ask'];
let shown = '';
function paint(key) {
  const v = $('view'), s = EMB.sections.find((x) => x.key === key); v.textContent = '';
  shown = key + '|' + ((EMB.version && EMB.version.id) || '') + '|' + (EMB.build_id || '');
  if (s) section(v, s); else DRAW[key](v);
}
function show(key) {
  if (KEEP.includes(key) && shown === key + '|' + ((EMB.version && EMB.version.id) || '') + '|' + (EMB.build_id || '')) return;
  paint(key);
}
const repaint = (...keys) => { if (keys.includes(ZP.tab)) paint(ZP.tab); };
function render() {
  const n = names(), H = EMB.hero || {};
  ZP.head({ eyebrow: 'Learning path \u00B7 ' + n.name, title: H.title || n.title, accent: H.accent, sub: [H.lede] });
  ZP.tabs(tabs(), show);
}

/* Export: the path as a document: cover, contents, objections and answers, what buyers say, where we win and lose,
   discovery, the 30-day plan, practice and quiz without the answers, then the document's own sections. Rules in the shared
   code. A learning path has no review, so its lines go in as written; quotes, deals, moments to watch, the manager
   view and personal progress stay on the page. */
function blocks() {
  const n = names(), ok = ZP.sayable();
  const B = ZP.coverBlocks(n.name, 'Learning path', EMB.company, EMB.builtAt);
  /* In the objections table what buyers say has a column of its own. */
  const entry = (r, apart) => {
    const doc = r.source === 'doc', head = doc ? ZP.clean(r.title) : ok(r.title);
    if (!head) return null;
    const sides = SIDES.map((k) => [k, r[k]]).filter((x) => x[1]), text = doc ? ZP.clean(r.text) : ok(r.text);
    /* What reps did on lost deals is a note about those deals: the lesson from them is in the learning lines.
       A line about a document line that no call touched is a note on the check, not course content. */
    const heard = [...new Set(sides.map((x) => ok(x[1].say)).filter(Boolean))];
    const said = (text === head ? [] : doc ? ZP.cells(text) : [text]).concat(apart ? [] : heard, sides.filter((x) => x[0] !== 'lost').map((x) => ok((x[1].rep || {}).text)), ok(r.publicNote),
      sides.flatMap((x) => x[1].learning || []).concat(r.check === 'unused' ? [] : r.learning || []).map((g) => ok(g.text)));
    return { head, heard, said: [...new Set(said.filter(Boolean))], adds: [], links: ZP.webLinks(r) };
  };
  const rest = EMB.sections.slice();
  const take = (re) => rest.filter((s) => re.test(s.key)).map((s) => { rest.splice(rest.indexOf(s), 1); return s; });
  const write = (s, title, columns) => ZP.section(B, title || s.title || s.tab, ZP.docRows(s.rows.filter(ZP.shown), (r) => entry(r, !!columns), columns));
  take(/objection/i).forEach((s) => write(s, s.origin === 'doc' ? '' : 'Objections and answers', ['Objection', 'What buyers say', 'How to answer']));
  [/^buyers-say$/, /^win$/, /^lose$/].forEach((re) => take(re).forEach((s) => write(s)));

  ZP.section(B, 'Discovery questions', list(EMB.discovery).map(ok).filter(Boolean).map((t) => ({ k: 'li', t }))
    .concat(take(/^discovery-/).flatMap((s) => ZP.docRows(s.rows, (r) => entry(r)))));

  /* A task that sends the rep to a call, a deal or the manager view is left out, and so is a hint about the page. */
  const toCall = (u) => /\/\/app\.zime\.ai\/|\/(recordings|calls)\//i.test(u || '') || quotes().some((q) => q.callUrl && String(u || '').indexOf(q.callUrl) === 0);
  const hint = (t) => ok(String(t || '').split(/(?<=[.!?])\s+/).filter((x) => !/\b(tabs?|manager view|ticks?|quotes?|recording|deals and|paste a)\b/i.test(x)).join(' '));
  const plan = [];
  list(EMB.path).forEach((ph) => {
    const rows = list(ph.tasks).filter((t) => t.tab !== 'deals' && !toCall(t.url) && ok(t.title))
      .map((t) => [t.day == null ? '' : String(t.day), ok(t.title), [{ t: hint(t.hint) }].concat(safe(t.url) ? [{ t: 'Open', url: t.url }] : [])]);
    if (rows.length) plan.push({ k: 'h3', t: ZP.clean(ph.title) }, { k: 'table', head: ['Day', 'Task', 'Details'], w: [10, 38, 52], rows });
  });
  ZP.section(B, '30-day plan', plan);

  const practice = [];
  list(EMB.scenarios).forEach((s) => {
    const setup = ok(s[2]);
    if (!ok(s[1]) || !setup) return;
    practice.push({ k: 'h3', t: ok(s[1]) }, { k: 'p', t: setup }, ...list(s[3]).map(ok).filter(Boolean).map((t) => ({ k: 'li', lead: 'Good looks like', t })));
  });
  /* A question that names a deal or repeats a quote is left out whole: without that part it has no sense. */
  const quiz = list(EMB.quiz).filter((q) => ok(q[0]) && q[1].every(ok));
  if (quiz.length) practice.push({ k: 'h3', t: 'Quiz' });
  quiz.forEach((q, i) => practice.push({ k: 'p', t: (i + 1) + '. ' + ok(q[0]) }, ...q[1].map((o) => ({ k: 'li', t: ok(o) }))));
  if (ok(EMB.quizPrompt)) practice.push({ k: 'p', t: 'Write your answer: ' + ok(EMB.quizPrompt) });
  ZP.section(B, 'Practice and quiz', practice);

  rest.forEach((s) => write(s));
  return B;
}

/* Personal progress, quiz tries, sign off and role play links stay in this page's own database. Versions and publish are in Zime. */
let state = { start: new Date().toLocaleDateString('en-CA'), done: {}, links: {}, tries: [] }, ready = false, db = null, user = null, me = null, mgr = false, signed = {}, plays = {}, team = [], sample = null, savedNote = 'Loading your progress...', queue = Promise.resolve();
const tasksAll = () => list(EMB.path).flatMap((p) => list(p.tasks));
const isDone = (s, id, uid) => (id === 'so' ? !!signed[uid] : !!(s.done && s.done[id]));
const pctOf = (s, uid) => { const all = tasksAll(); return all.length ? Math.round(all.filter((t) => isDone(s, t.id, uid)).length / all.length * 100) : 0; };
const score = (a) => list(EMB.quiz).filter((q, i) => a[i] === q[2]).length;
const shuffle = (n) => { const o = Array.from({ length: n }, (x, i) => i); for (let i = n - 1; i > 0; i -= 1) { const j = Math.floor(Math.random() * (i + 1)), t = o[i]; o[i] = o[j]; o[j] = t; } return o; };
function due(d) { const x = new Date(state.start + 'T00:00:00'); if (isNaN(x) || d == null) return d == null ? '' : 'Day ' + d; x.setDate(x.getDate() + d - 1); return 'Due ' + ZP.fmtDate(x.toLocaleDateString('en-CA')); }
const saved = (t) => { savedNote = t; const n = $('saved'); if (n) n.textContent = t; };
function save() {
  if (db && me) queue = queue.then(() => db.doc('progress/' + me).set(JSON.parse(JSON.stringify(state)))).then(() => saved('Saved. Your manager can see this.'), () => saved('Not saved. Ask the page owner for contributor access.'));
  else { try { localStorage.setItem('clp-' + EMB.slug, JSON.stringify(state)); saved('Saved in this browser only.'); } catch (e) { saved('Not saved. This browser blocks page storage.'); } }
}
function merge(d) { if (d) state = { start: d.start || state.start, done: Object.assign({}, d.done), links: Object.assign({}, d.links), tries: Array.isArray(d.tries) ? d.tries.slice(-10) : [] }; }
function local() { try { merge(JSON.parse(localStorage.getItem('clp-' + EMB.slug))); } catch (e) { /* start empty */ } db = null; ready = true; saved('Saved in this browser only.'); repaint('path', 'quiz', 'manager'); }

ZP.init({ data: EMB, render, blocks, title: () => names().title });
if (!(window.claude && window.claude.use)) local();
else {
  const use = (k) => Promise.resolve().then(() => window.claude.use(k)).catch(() => null);
  use('sample').then((s) => { sample = s || null; repaint('ask'); });
  Promise.all([use('db'), use('user')]).then(([d, u]) => {
    if (!d || !u) { local(); return; }
    db = d; user = u;
    Promise.all([user.id(), user.canEdit()]).then(([id, ed]) => {
      me = id; mgr = !!ed; if (!me) { local(); return; }
      const t = setTimeout(() => saved('Still loading. Check your connection.'), 10000);
      db.doc('progress/' + me).get().then((s) => { clearTimeout(t); if (s && s.exists) merge(s.data()); ready = true; saved('Your manager can see what you save here.'); repaint('path', 'quiz'); }, () => { clearTimeout(t); local(); });
      db.doc('config/roleplays').onSnapshot((s) => { plays = s && s.exists ? Object.assign({}, s.data()) : {}; repaint('practice'); }, () => {});
      if (mgr) {
        db.collection('progress').onSnapshot((q) => { team = q.docs.map((x) => ({ id: x.id, d: x.data() })); repaint('manager'); }, () => {});
        db.collection('signoffs').onSnapshot((q) => { signed = {}; q.docs.forEach((x) => { signed[x.id] = 1; }); repaint('manager', 'path'); }, () => {});
      } else { repaint('manager'); db.doc('signoffs/' + me).onSnapshot((s) => { signed = {}; if (s && s.exists) signed[me] = 1; repaint('path'); }, () => {}); }
    }, () => local());
  });
}
</script>
</body>
</html>

```



&nbsp;