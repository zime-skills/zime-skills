A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```html
    return { versionId: r.version_id, credits: r.cost ? r.cost.credits : null, available: r.cost && r.cost.credits_available != null ? r.cost.credits_available : null, deals: r.selection ? r.selection.deals : null, calls: r.selection ? r.selection.calls : null };
  };
  Z.status = (a) => Z.call('status', { version_id: a.versionId }).then((r) => ({ failed: r.status === 'failed' || r.status === 'cancelled', done: r.status === 'completed' || r.status === 'partial' }));

  /* Small parts */
  ZP.el = el; ZP.link = link; ZP.btn = btn; ZP.plural = plural; ZP.safe = safe; ZP.cap = cap; ZP.SIDES = SIDES; ZP.SRC = SRC; ZP.list = list; ZP.cut = cut; ZP.replyOf = replyOf;
  ZP.sideLabel = (k) => (SIDE[k] ? SIDE[k][1] : '');
  ZP.why = () => (wait ? 'Connecting to Zime...' : !mcp ? 'Zime is not connected in your Claude.' : viewing ? 'Go back to the current version to review.' : '');
  ZP.na = () => el('span', 'z-na', 'N/A');
  ZP.chip = (side) => el('span', 'z-chip ' + side, SIDE[side][0]);
  ZP.fmtDate = (d) => { const x = new Date(/^\d{4}-\d{2}-\d{2}$/.test(d) ? d + 'T00:00:00Z' : d); return !d || isNaN(x) ? '' : x.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' }); };
  ZP.ts = (sec) => Math.floor(sec / 60) + 'm ' + String(Math.floor(sec % 60)).padStart(2, '0') + 's';
  ZP.err = (e) => fail(e).message;
  /* A note written for the reader of the Sources tab: sentences about the build (tool and field names, hand-read times)
     are left out, and a date written as 2026-10-02 reads like every other date on the page. */
  const INTERNAL = /\b(rep\.(followed|text)|byState|repRepliesChecked|get_transcript|ask_zime|get_contact|prep_note|list_(deals|meetings|accounts)|artifact_[a-z_]+|dealIds?|callUrl|callType|quoteTotal|publicNote|build_id|build script|asked list|hand[- ]?(read|timed)|read by hand|[a-z_]+\.json)\b/i;
  ZP.reader = (t) => String(t || '').split(/(?<=[.!?])\s+/).filter((x) => !INTERNAL.test(x)).join(' ').replace(/\b\d{4}-\d{2}-\d{2}\b/g, (d) => ZP.fmtDate(d) || d).trim();
  ZP.say = (t, kind) => {
    let m = document.getElementById('z-msg');
    if (!m) { m = el('p'); m.id = 'z-msg'; m.setAttribute('role', 'status'); (document.querySelector('main') || document.body).prepend(m); }
    m.textContent = t || ''; m.className = 'z-msg' + (kind ? ' ' + kind : '');
    const x = document.getElementById('z-exm'); if (x) { x.textContent = m.textContent; x.className = m.className; }
  };
  const open = {};
  ZP.clamp = (text) => {
    const p = el('p', '', text); if (text.length <= 260) return p;
    const w = el('div'), m = el('button', 'z-more'); m.type = 'button';
    const set = (on) => { p.style.cssText = on ? '' : 'display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden'; m.textContent = on ? 'Show less' : 'Show more'; };
    set(!!open[text]); m.onclick = () => { open[text] = !open[text]; set(open[text]); }; w.append(p, m); return w;
  };
  /* The label is the time of the quote and the link opens at that same second: a "t" already in the link is set to it. */
  /* The label is the time the quote starts. The link opens the call LEAD seconds earlier, on purpose, so the lead-in is heard: the same rule as Zime's own call links. */
  const LEAD = 5;
  ZP.play = (a, date) => { const d = ZP.fmtDate(date); if (d) a.textContent = d; const NS = 'http://www.w3.org/2000/svg', s = document.createElementNS(NS, 'svg'), g = document.createElementNS(NS, 'path'); [['viewBox', '0 0 16 16'], ['width', '12'], ['height', '12'], ['aria-hidden', 'true']].forEach((x) => s.setAttribute(x[0], x[1])); [['d', 'M4 2.5 13 8 4 13.5Z'], ['fill', 'none'], ['stroke', 'currentColor'], ['stroke-width', '1.5'], ['stroke-linejoin', 'round']].forEach((x) => g.setAttribute(x[0], x[1])); s.append(g); s.style.cssText = 'margin-right:6px;vertical-align:-1px'; a.prepend(s); a.setAttribute('aria-label', 'Play this moment' + (d ? ', ' + d : '')); a.style.whiteSpace = 'nowrap'; return a; };
  const callLink = (q) => ZP.play(rawCall(q), q.date); const rawCall = (q) => { const u = String(q.callUrl), t = Math.max(0, q.sec - LEAD); return q.sec == null ? link('Play call', u) : link('Play this moment', /[?&]t=\d+/.test(u) ? u.replace(/([?&])t=\d+/, '$1t=' + t) : u + (u.indexOf('?') < 0 ? '?' : '&') + 't=' + t); };
  ZP.quote = (q, withChip) => {
    const f = el('figure', 'z-q'), by = el('div', 'z-by'), d = deals[q.dealId];
    if (withChip && d) by.append(ZP.chip(d.outcome));
    if (q.speaker) by.append(el('span', '', q.speaker));
    if (d) by.append(link(d.name, d.url));
    if (q.date && !(safe(q.callUrl) && !q.noTime)) by.append(el('span', '', ZP.fmtDate(q.date)));
    if (q.stage) by.append(el('span', '', q.stage));
    if (safe(q.callUrl) && !q.noTime) { if (q.sec != null) by.append(el('span', '', 'call at ' + ZP.clock(q.sec))); by.append(callLink(q)); }
    f.append(el('p', '', '\u201C' + q.text + '\u201D'), by); return f;
  };
  /* Each deal is a link to its Pipeline review page in Zime: the deal's own url. */
  ZP.dealItems = (ids, bare) => (ids || []).map((id) => deals[id]).filter(Boolean).map((d) => ({ t: d.name, url: d.url, sub: [!bare && SIDE[d.outcome] && SIDE[d.outcome][0], d.stage, closed(d)].filter(Boolean).join(' \u00B7 ') }));
  const dealList = (items) => { const box = el('ul', 'z-list'); items.forEach((x) => { const li = el('li'); li.append(link(x.t, x.url)); if (x.sub) li.append(el('small', '', x.sub)); box.append(li); }); return box; };
  ZP.dealList = dealList;
  ZP.num = (n, word, list) => {
    const t = plural(n, word);
    if (!n || !list) return el('span', 'z-num', t);
    if (typeof list === 'string') { const a = el('a', 'z-num', t); a.href = list; if (safe(list)) { a.target = '_blank'; a.rel = 'noopener noreferrer'; } return a; }
    const b = el('button', 'z-num', t); let box = null; b.type = 'button'; b.setAttribute('aria-expanded', 'false');
    b.onclick = () => {
      if (box) { box.remove(); box = null; } else {
        box = dealList(typeof list === 'function' ? list() : list);
        (b.closest('.z-mr') || b).after(box);
      }
      b.setAttribute('aria-expanded', String(!!box));
    };
    return b;
  };

  /* Learning lines and review */
  ZP.lines = (sections) => (sections || D.sections).flatMap((s) => s.rows.flatMap((row) => SIDES.flatMap((side) => ((row[side] && row[side].learning) || []).map((line) => ({ line, row, side }))).concat((row.learning || []).map((line) => ({ line, row, side: null })))));
  function settle(answer) {
    const by = {}; answer.forEach((a) => { by[a.id] = a; });
    ZP.lines().forEach((x) => {
      const a = by[x.line.id], g = x.line; if (!a || !a.status) return;
      const text = a.text || g.text;
      /* Edited: Zime says so (edited on a review answer, original on a page read), or the text is no longer the one this
         page was built with. Stored in Zime, so the mark is there again after a reload. */
      const edited = a.edited === true || (a.original != null && a.original !== text) || (built[g.id] !== undefined && text !== built[g.id]) || (a.edited === undefined && a.original === undefined && !!g.edited && text === g.text);
      Object.assign(g, { status: a.status, by: a.by || '', at: a.at || '', text, edited });
    });
  }
  /* A decision on the published version is saved, and reps do not see it until Publish is pressed again. The page says so
     in one line under the heading. Zime sends the same fact as version.changedSincePublish. */
  const since = () => {
    const v = D.version || {}, s = document.getElementById('z-sub'), on = v.state === 'published' && !!v.changedSincePublish;
    let n = document.getElementById('z-chg');
    if (on && !n && s) { n = el('p', 'z-sub', 'Changes since publish. Press Publish to update what reps see.'); n.id = 'z-chg'; s.after(n); } else if (!on && n) n.remove();
  };
  /* A battle card changes for reps only by an approved line; a playbook or a learning path by any decision or edit. */
  const decided = (answer) => { const v = D.version; settle(answer); if (v && v.state === 'published' && answer.length && (!card() || answer.some((a) => a.status === 'approved'))) v.changedSincePublish = true; since(); };
  ZP.reviewAll = async (lines, decision) => {
    try { decided(await Z.review({ ids: idsOf(lines), decision })); O.render(); } catch (e) { ZP.say(notSaved(e), 'err'); }
  };
  /* Review progress. One filter, "needs review", shared by the bar and by every section heading. It resets on reload. */
  const isOpen = (g) => (g.status || 'pending') === 'pending';
  const reviews = () => D.kind !== 'learning_path';
  const linesIn = (rows) => ZP.lines(rows ? [{ rows }] : null).filter((x) => !twins.has(x.row)).map((x) => x.line);
  ZP.shown = (r) => !twins.has(r);
  ZP.keep = (r) => ZP.shown(r) && (!needs || linesIn([r]).some(isOpen));
  const setNeeds = (on) => {
    needs = on;
    /* Turned on where no row table is on screen (an overview): go to the first tab that has a row to review. */
    const s = on && !document.querySelector('#view .z-blk') && D.sections.find((x) => linesIn(x.rows).some(isOpen));
    if (s) location.hash = '#' + (s.tabKey || s.key); else O.render();
  };
  ZP.needsNote = () => { if (!needs) return ''; const n = el('div', 'z-banner', 'Showing only rows that need review.'); n.append(btn('Show all rows', 'sm', () => setNeeds(false))); return n; };
  const approveAll = (todo) => { const b = btn(todo.length === 1 ? 'Approve 1' : 'Approve all ' + todo.length, 'sm', () => ZP.reviewAll(todo, 'approved')), why = ZP.why(); b.disabled = !!why; b.title = why; return b; };
  ZP.sectionHead = (title, rows, tag) => {
    const h = el('div', 'z-sh'), tail = el('span');
    tail.style.display = 'contents'; h.append(el('h2', '', title)); if (tag) h.append(el('span', 'z-tag', tag)); h.append(tail);
    const fill = () => {
      const all = linesIn(rows), todo = all.filter(isOpen), c = el('button', 'z-cnt', (all.length - todo.length) + ' of ' + all.length + ' reviewed');
      tail.textContent = ''; if (!all.length) return;
      c.type = 'button'; c.title = needs ? 'Show all rows' : 'Show only rows that need review'; c.setAttribute('aria-pressed', String(needs)); c.onclick = () => setNeeds(!needs);
      tail.append(c); if (todo.length) tail.append(approveAll(todo));
    };
    if (rows && reviews()) { fill(); live.push(fill); }
    return h;
  };
  ZP.reviewBar = (rows) => {
    if (!reviews()) return '';
    const p = el('div', 'z-prog');
    const fill = () => {
      const all = linesIn(rows), todo = all.filter(isOpen), bar = el('div', 'bar'), i = el('i');
      i.style.width = (all.length ? Math.round((all.length - todo.length) / all.length * 100) : 0) + '%'; bar.append(i); p.textContent = '';
      p.append(el('b', '', all.length ? (all.length - todo.length) + ' of ' + plural(all.length, 'suggestion') + ' reviewed' : 'No suggestions on this ' + ZP.doc + '.'), bar);
      if (todo.length || needs) p.append(btn(needs ? 'Show all rows' : 'Needs review (' + todo.length + ')', 'sm', () => setNeeds(!needs)));
      if (todo.length) p.append(approveAll(todo));
    };
    fill(); live.push(fill); return p;
  };
  /* The hero and the deal tiles. */
  ZP.head = (h) => {
    H = h || H; const v = D.version || {}, t = String(H.title || ''), i = H.accent ? t.indexOf(H.accent) : -1, h1 = document.getElementById('z-h1');
    document.title = O.title(); document.getElementById('z-eb').textContent = H.eyebrow || ''; h1.textContent = '';
    if (i >= 0) h1.append(document.createTextNode(t.slice(0, i)), el('span', 'z-acc', H.accent), document.createTextNode(t.slice(i + H.accent.length))); else h1.textContent = t;
    if (v.state) h1.append(el('span', 'z-state ' + v.state, STATE[v.state] || v.state));
    const sub = document.getElementById('z-sub'); sub.textContent = '';
    /* A part is a text, or {text, label, url}: the text, then the label as a link. The part "\n" starts a new line; noVersion
       leaves the version number out of the line. */
    let first = true;
    [H.noVersion ? '' : v.number ? 'Version ' + v.number : ''].concat(H.sub || []).filter(Boolean).forEach((x) => {
      if (x === '\n') { if (!first) sub.append(el('br')); first = true; return; }
      if (!first) sub.append(' \u00B7 '); first = false;
      if (typeof x === 'string') sub.append(x); else sub.append(x.text || '', link(x.label, x.url));
    });
    since();
  };
  const TILES = [['Deals', '', 'Deals'], ['Won', 'won', 'Won deals'], ['Lost', 'lost', 'Lost deals']]; /* the tiles shown: [label, outcome, panel title]; '' counts every deal */
  const TILE_WORD = 'deal'; /* the word after the number ("22 deals"); '' shows the number alone */
  ZP.tiles = () => {
    const w = el('div', 'z-stats'), all = D.deals || [];
    const picked = (D.kind !== 'battle_card' && D.filter && D.filter.outcomes) || [];
    TILES.forEach((x) => { const ids = all.filter((d) => !x[1] || d.outcome === x[1]).map((d) => d.id), t = el('div', 'z-stat ' + x[1]); if (x[1] && !ids.length && picked.length && picked.indexOf(x[1]) < 0) return; t.append(el('span', 'k', x[0]), ZP.dealCount(ids.length, TILE_WORD, x[2], ids, x[1])); w.append(t); });
    return w;
  };
  /* Pipeline review with its filters in the link, the way Winbook builds it (/accounts/pipeline-review?filterValues=).
     A short list of deals is named one by one. A list too long for a link can only be told as "this competitor, closed in
     the card's dates", plus the stage categories when the data carries them (stageCategories.won / .lost). */
  const REVIEW = '/accounts/pipeline-review', MAX_URL = 4000;
  /* The stage names of one outcome, from the deal list, when a playbook or learning path carries no stageCategories.
     A battle card keeps its own links, so it gets only the data's own list. */
  const stageCats = (o) => {
    if (D.stageCategories || D.kind === 'battle_card') return (D.stageCategories || {})[o] || null;
    const names = [...new Set((D.deals || []).filter((d) => d.outcome === o && d.stage).map((d) => d.stage))];
    return names.length ? names : null;
  };
  const origin = () => {
    const b = String((D.links && D.links.base) || '').replace(/\/+$/, ''); if (safe(b)) return b;
    const u = (D.deals || []).map((d) => d.url).find(safe); return u ? u.split('/').slice(0, 3).join('/') : '';
  };
  const reviewUrl = (filters) => origin() + REVIEW + '?filterValues=' + encodeURIComponent(JSON.stringify(filters)) + '&role=all_access';
  const byCompetitor = (cats) => {
    const s = D.subject || {}, c = D.closedDeals || {};
    if (!origin() || s.type !== 'competitor' || !s.name || c.basis === 'open' || !c.closeFrom || !c.closeTo) return '';
    /* No outcome asked: every closed category, when the data names them. */
    const won = stageCats('won'), lost = stageCats('lost'), use = cats || (won && lost ? won.concat(lost) : null);
    const f = { competition_name: [s.name] }; if (use && use.length) f.deal_stage_category = use;
    f.deal_close_date = { from: c.closeFrom, to: c.closeTo };
    return reviewUrl(f);
  };
  /* The link that lists exactly these deals, or '' when no link can say that. */
  ZP.reportUrl = (ids, outcome) => {
    const found = (ids || []).map((id) => deals[id]).filter(Boolean);
    if (!origin() || !found.length) return '';
    /* Deal names repeat across years: the card's close dates keep a same-named older deal out of the list. */
    const c = D.closedDeals || {}, named = { deal_name: [...new Set(found.map((d) => d.name))] };
    if (c.basis !== 'open' && c.closeFrom && c.closeTo) named.deal_close_date = { from: c.closeFrom, to: c.closeTo };
    const own = outcome ? stageCats(outcome) : null; if (own && own.length) named.deal_stage_category = own;
    const byName = reviewUrl(named);
    if (byName.length <= MAX_URL) return byName;
    if (found.length !== (D.deals || []).filter((d) => !outcome || d.outcome === outcome).length) return '';
    const cats = outcome ? stageCats(outcome) : null;
    return outcome && !(cats && cats.length) ? '' : byCompetitor(cats);
  };
  ZP.dealCount = (n, word, title, ids, outcome, row) => {
    const t = plural(n, word); if (!n) return el('span', 'z-num', t);
    const b = el('button', 'z-num', t); b.type = 'button'; b.setAttribute('aria-haspopup', 'dialog'); b.title = 'Open the deals and evidence'; b.onclick = () => ZP.dealsPanel(title, ids, outcome, row); return b;
  };
  /* What approving a line does, from its action. A learning path has no review, so its lines carry no label. */
  const ACT = { add: ['Add to your ', 1], change: ['Add to your ', 1], remove: ['Remove from your ', 1], ask: ['Ask reps to do this better', 0], do: ['Ask reps to do this', 0], dont: ['Ask reps to avoid this', 0] };
  const actOf = (g) => ACT[String((g && g.action) || 'add').toLowerCase().replace(/[^a-z]/g, '')];
  ZP.actionLabel = (g) => { const a = reviews() && actOf(g); return !a || (a === ACT.remove && !hasDoc()) ? '' : a[1] ? a[0] + ZP.doc : a[0]; };
  ZP.review = (g) => {
    const box = el('div'); box.dataset.id = g.id;
    const label = () => { const t = ZP.actionLabel(g); return t ? el('span', 'z-la', t) : ''; };
    const send = async (change) => {
      box.querySelectorAll('button,textarea').forEach((b) => { b.disabled = true; });
      try { decided(await Z.review(Object.assign({ ids: idsOf([g]) }, change))); draw(); live.forEach((f) => f()); } catch (e) { draw(notSaved(e)); }
    };
    const edit = () => {
      const t = el('textarea'), a = el('div', 'z-rv'); t.value = g.text; t.maxLength = 2000; t.setAttribute('aria-label', 'Edit suggestion');
      a.append(btn('Save', 'sm pri', () => { const v = t.value.trim(); if (v && v !== g.text) send({ text: v }); else draw(); }), btn('Cancel', 'sm', () => draw()));
      box.textContent = ''; box.append(label(), t, a); t.focus();
    };
    function draw(note) {
      const s = g.status || 'pending', p = el('p', 'z-lt'), a = el('div', 'z-rv'), why = ZP.why();
      const add = (label, fn) => { const b = btn(label, 'sm', fn); b.disabled = !!why; b.title = why; a.append(b); };
      box.className = 'z-ln' + (ZP.actionLabel(g) && !actOf(g)[1] ? ' rep' : '') + (s === 'approved' ? ' ok' : s === 'rejected' ? ' rej' : ''); box.textContent = '';
      p.textContent = g.text; if (g.edited) p.append(el('span', 'z-tag', 'Edited'));
      if (D.kind !== 'learning_path') { if (s === 'pending') { add('Approve', () => send({ decision: 'approved' })); add('Reject', () => send({ decision: 'rejected' })); } else add('Undo', () => send({ decision: 'pending' })); }
      add('Edit', edit);
      if (note) a.append(el('span', 'z-err', note));
      box.append(label(), p, a);
    }
    box.zDraw = () => draw(); draw(); return box;
  };
  /* Row-level lines. A line whose side has no deal on the row keeps its side: it gets that side's label. */
  const topRow = (...parts) => { const m = el('div', 'z-mr'); m.append(...parts); return m; };
  ZP.learning = (c, list, label) => {
    let cur;
    (list || []).forEach((g) => {
      const k = SIDE[g.side] ? g.side : '';
      if (k !== cur) {
        cur = k;
        if (k) c.append(topRow(el('span', 'z-lh ' + k, SIDE[k][1]))); else if (label) c.append(el('span', 'z-lh', label));
      }
      c.append(ZP.review(g));
    });
  };

  /* Row grid: column 1 spans the row, columns 2 to 4 get one cell per side, so every divider is one line.
     The Won, Lost or Open chip is drawn once per side, in column 2 with the deal count. Column 3 starts with its text
     and column 4 with its label. */
  ZP.cols = (rows) => [(rows.some((r) => r.source === 'doc') ? 'In your ' : 'Add to your ') + ZP.doc, 'What customers say', 'How rep responded', 'What Zime suggests'];
  ZP.row = (r, cols, tagged) => {
    const L = cols || ZP.cols([r]), present = sidesOf(r), e = el('div', 'z-grid z-row'); e.dataset.id = r.id;
    const cell = (col, i, side) => {
      const c = el('div', 'z-c z-c' + col + (i ? ' z-nx' : ''));
      c.dataset.l = L[col - 1]; c.style.gridRow = col === 1 ? '1 / span ' + Math.max(1, present.length) : String(i + 1);
      if (side) c.dataset.side = side;
      e.append(c); return c;
    };
    const learn = (c, list) => (list || []).forEach((g) => c.append(ZP.review(g)));
    const c1 = cell(1, 0);
    /* One tag: the check tag says where the row comes from too. */
    /* One tag. A line that is in the calls and not in the document is New. The heading says where the other lines come from, so they carry no check tag and no document tag. */
    const src = r.source in SRC ? SRC[r.source] : r.source, tag = hasDoc() && (r.check === 'missing' || r.source === 'calls') ? el('span', 'z-tag warn', 'New') : !tagged && src && r.source !== 'doc' ? el('span', 'z-tag', src) : null;
    if (tag) c1.append(topRow(tag));
    c1.append(el('p', 'z-t', r.title || ''));
    if (r.text) c1.append(ZP.clamp(r.text));
    if ((r.links || []).some((l) => safe(l.url))) { const d = el('div', 'z-links'); r.links.filter((l) => safe(l.url)).forEach((l) => d.append(link(l.label || l.url.split('/')[2], l.url))); c1.append(d); }
    if (!present.length) {
      cell(2, 0).append(ZP.na()); cell(3, 0).append(ZP.na());
      const c4 = cell(4, 0); ZP.learning(c4, r.learning);
      if (!(r.learning || []).length) c4.append(ZP.na());
      return e;
    }
    present.forEach((k, i) => {
      const x = r[k], c2 = cell(2, i, k), c3 = cell(3, i, k), cust = custOf(x), reps = repsOf(x), f = x.rep && x.rep.followed;
      const last = i === present.length - 1 && (r.learning || []).length;
      /* The learning cell of a side with no lines is left out: no heading and no N/A, unless the side has quotes to show. */
      const noLines = !(x.learning || []).length, c4 = !noLines || last || cust.length ? cell(4, i, k) : null;
      /* The deal count opens the side panel with every deal and call moment of the side. */
      const n = x.deals || 0;
      const count = n ? el('button', 'z-num', plural(n, 'deal')) : el('span', 'z-num', plural(n, 'deal'));
      if (n) { count.type = 'button'; count.dataset.state = 'all'; count.setAttribute('aria-haspopup', 'dialog'); count.title = 'Open the deals and evidence'; count.onclick = () => ZP.panel(r, k, 'all'); }
      c2.append(topRow(ZP.chip(k), count));
      /* Columns 2 and 3 show the summary. With no summary text, the first quote stands in, cut short. */
      if (x.say || cust.length) c2.append(x.say ? ZP.clamp(x.say) : el('p', '', '\u201C' + cut(cust[0].text, 160) + '\u201D'));
      /* Column 3 is the rep's answer in full, with the speaker's name; left empty when no rep reply was read. */
      const reply = (x.rep && x.rep.text) || (reps.length && reps[0].text ? (reps[0].speaker || REP) + ': \u201C' + reps[0].text + '\u201D' : '');
      if (reply) c3.append(ZP.clamp(reply));
      /* Three bars, zeros included. Each opens the evidence panel on its state. */
      if (f) {
        const fb = el('div', 'z-fb');
        FOL.forEach((s) => {
          const d = el('button', '', s[0]), t = plural(f[s[1]] || 0, 'deal');
          d.type = 'button'; d.dataset.state = s[1]; d.setAttribute('aria-haspopup', 'dialog'); d.setAttribute('aria-label', s[0] + ' ' + t); d.title = 'Open the deals and evidence';
          d.append(el('b', '', t)); d.onclick = () => ZP.panel(r, k, s[1]); fb.append(d);
        });
        c3.append(fb);
      }
      if (!c4) return;
      c4.append(topRow(el('span', 'z-lh ' + k, SIDE[k][1])));
      learn(c4, x.learning);
      if (noLines) cust.slice(0, 3).forEach((q) => c4.append(el('p', '', (q.speaker ? q.speaker + ': ' : '') + '\u201C' + cut(q.text, 200) + '\u201D')));
      if (last) ZP.learning(c4, r.learning);
    });
    return e;
  };
  /* The source label every row shares, or ''. It then stands once, in the table heading. */
  const oneSource = (rows) => (rows.length && rows.every((r) => r.source === rows[0].source) ? (rows[0].source === 'web' ? SRC.web : '') : '');
  ZP.oneSource = oneSource;
  /* A column that is N/A or empty in every row of the table is left out, heading and cells. */
  const WIDTH = ['1.1fr', '1fr', '1fr', '1.2fr'];
  const dropEmpty = (b) => {
    const keep = [1, 2, 3, 4].filter((n) => n === 1 || [...b.querySelectorAll('.z-row > .z-c' + n)].some((c) => !/^(N\/A)?$/.test(c.textContent.trim())));
    if (keep.length === 4) return;
    const cols = keep.map((n) => 'minmax(0,' + WIDTH[n - 1] + ')').join(' ');
    [...b.children].forEach((g) => {
      g.style.gridTemplateColumns = cols;
      const cells = [...g.children];
      cells.forEach((c, i) => {
        const n = g.classList.contains('z-hd') ? i + 1 : Number((c.className.match(/z-c([1-4])/) || [])[1]);
        if (keep.indexOf(n) < 0) c.remove(); else if (!g.classList.contains('z-hd')) c.style.gridColumn = String(keep.indexOf(n) + 1);
      });
    });
  };
  ZP.rowGrid = (rows, cols) => {
    const mine = rows.filter((r) => r.source === 'doc'), rest = rows.filter((r) => r.source !== 'doc');
    if (mine.length && rest.length) { const f = document.createDocumentFragment(); f.append(ZP.rowGrid(mine), ZP.rowGrid(rest)); return f; }
    const L = cols || ZP.cols(rows), b = el('div', 'z-blk'), hd = el('div', 'z-grid z-hd');
    const one = oneSource(rows);
    L.forEach((x, i) => { const h = el('span', '', x); if (!i && one) h.append(el('span', 'z-tag', one)); hd.append(h); }); b.append(hd); rows.forEach((r) => b.append(ZP.row(r, L, !!one)));
    if (D.kind !== 'battle_card') dropEmpty(b);
    return b;
  };

  /* Tabs: the open tab is the link hash, so a reload keeps it. */
  let router = null;
  ZP.tabs = (tabs, show) => {
    const nav = document.getElementById('z-nav'); nav.textContent = '';
    tabs = tabs.filter((t) => t.n !== 0);
    tabs.forEach((t) => { const a = el('a', 'z-tab', t.label); a.href = '#' + t.key; a.dataset.k = t.key; if (t.tag) a.append(el('span', 'z-tag', t.tag)); if (t.n != null) a.append(el('span', 'z-n', String(t.n))); nav.append(a); });
    const go = (ev) => {
      let h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch (e) { h = ''; }
      if (!tabs.some((t) => t.key === h)) h = tabs[0].key;
      nav.querySelectorAll('.z-tab').forEach((a) => { if (a.dataset.k === h) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
      /* On a narrow screen the tab bar scrolls sideways: bring the open tab into it. */
      const cur = nav.querySelector('[aria-current=page]'); if (cur) nav.scrollLeft += cur.getBoundingClientRect().left - nav.getBoundingClientRect().left - 18;
      ZP.tab = h; live = []; show(h);
      /* The review bar is on every tab: a tab that did not place it gets it at the top. */
      const v = document.getElementById('view'); if (v && reviews() && !v.querySelector('.z-prog')) v.prepend(ZP.reviewBar());
      if (ev) { const top = nav.getBoundingClientRect().top + window.scrollY; if (window.scrollY > top) window.scrollTo(0, top); }
    };
    if (router) window.removeEventListener('hashchange', router);
    router = go; window.addEventListener('hashchange', go); go();
  };
  ZP.redraw = () => { if (router) router(); };
  ZP.reload = () => { load(D); O.render(); };

  /* The one dialog */
  /* The dialog keeps the keyboard inside it and gives the focus back to the button that opened it. */
  let opener = null;
  ZP.closeModal = () => { const m = document.getElementById('z-modal'); if (!m || m.hidden) return; m.hidden = true; if (opener && opener.isConnected) opener.focus(); opener = null; };
  ZP.modal = (build, wide) => {
    let m = document.getElementById('z-modal');
    if (!m) {
      m = el('div', 'z-modal'); m.id = 'z-modal'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m.setAttribute('aria-labelledby', 'z-mh'); m.hidden = true; m.append(el('div'));
      m.onclick = (e) => { if (e.target === m) ZP.closeModal(); };
      document.addEventListener('keydown', (e) => {
        if (m.hidden) return; if (e.key === 'Escape') { ZP.closeModal(); return; } if (e.key !== 'Tab') return;
        const f = [...m.querySelectorAll('button,a[href],textarea,input')].filter((x) => !x.disabled), at = f.indexOf(document.activeElement), edge = e.shiftKey ? 0 : f.length - 1;
        if (f.length && (at < 0 || at === edge)) { e.preventDefault(); f[e.shiftKey ? f.length - 1 : 0].focus(); }
      });
      document.body.append(m);
    }
    if (m.hidden) opener = document.activeElement;
    const b = m.firstChild; b.className = 'z-mbox' + (wide === 'dw' ? ' dw' : wide ? ' wide' : ''); m.classList.toggle('dw', wide === 'dw'); b.textContent = ''; build(b); m.hidden = false;
    const f = b.querySelector('button'); if (f) f.focus();
  };
  /* The subject types that carry their type in the page title. */
  ZP.LENS = ['objection', 'pain', 'stage', 'industry', 'region'];
  ZP.named = (s) => s.name + (ZP.LENS.indexOf(s.type) >= 0 ? ' ' + s.type : '');
  /* The side panel: one card per deal, its call moments and the rep's answers. Every deal and evidence count opens it. */
  const STEP = 100, PER_CARD = 3;
  const OUT = { won: ['Won deals', 'won'], lost: ['Lost deals', 'loss'], open: ['Open deals', 'warn'], all: ['All deals', ''] };
  const BADGE = { followed: 'won', partly: 'warn', notFollowed: 'loss' };
  const closed = (d) => (ZP.fmtDate(d.close) ? (d.outcome === 'open' ? 'close date ' : 'closed ') + ZP.fmtDate(d.close) : '');
  ZP.clock = (sec) => { const s = Math.floor(sec % 60), m = Math.floor(sec / 60); return (m >= 60 ? Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0') : m) + ':' + String(s).padStart(2, '0'); };
  const notSaved = (e) => { const c = ZP.err(e).replace(/\s*Nothing was saved\./, ''); return 'Your changes were not saved. ' + c + (/try|reload|reconnect|ask |open |press|go back/i.test(c) ? '' : ' Try again.'); };
  /* One call moment per quote. A rep reply that also stands as a quote of its own is counted and drawn once. */
  const moments = (quotes) => {
    const nested = {}, seen = {};
    quotes.forEach((q) => { if (q.role !== 'rep' && q.reply && q.reply.text) nested[q.callUrl + '|' + same(q.reply.text)] = 1; });
    return quotes.slice().sort((a, b) => (b.reply ? 1 : 0) - (a.reply ? 1 : 0)).filter((q) => {
      const k = q.callUrl + '|' + q.sec + '|' + same(q.text);
      if (seen[k] || (q.role === 'rep' && nested[q.callUrl + '|' + same(q.text)])) return false;
      seen[k] = 1; return true;
    });
  };
  /* Every quote the page holds, wherever it stands. */
  const allQuotes = () => {
    const out = [], walk = (o, key) => {
      if (!o || typeof o !== 'object' || key === 'deals' || key === 'reply') return;
      if (typeof o.text === 'string' && o.text && (o.callUrl || (o.dealId && o.speaker))) out.push(o);
      Object.keys(o).forEach((k) => walk(o[k], k));
    };
    walk(D, ''); return out;
  };
  const playLink = (q) => (safe(q.callUrl) && !q.noTime ? Object.assign(callLink(q), { className: 'zp-play' }) : null);
  const who = (q) => (q.role === 'rep' ? 'Rep' : q.role === 'coach' ? 'Coaching' : 'Buyer') + (q.sec == null ? '' : ' \u00B7 call at ' + ZP.clock(q.sec));
  const moment = (q) => {
    const m = el('div', 'zp-m'), by = el('div', 'zp-by'), a = playLink(q), rp = q.reply && q.reply.text ? q.reply : null;
    m.append(el('blockquote', '', '\u201C' + q.text + '\u201D')); by.append(el('span', '', who(q))); if (a) by.append(a); m.append(by);
    if (rp) {
      const r = el('div', 'zp-rep'), p = el('p'), st = FOL.find((s) => s[1] === rp.followed);
      p.append(el('b', '', 'Rep: '), document.createTextNode(rp.text)); r.append(p);
      const foot = el('div', 'zp-by'), own = rp.sec != null && (q.sec == null || Math.abs(rp.sec - q.sec) > 60) ? playLink(Object.assign({}, q, { sec: rp.sec, noTime: false })) : null;
      if (st) foot.append(el('span', 'zp-badge ' + BADGE[st[1]], st[0]));
      if (own) { own.setAttribute('aria-label', 'Play the rep reply'); foot.append(own); }
      if (foot.children.length) r.append(foot);
      m.append(r);
    }
    return m;
  };
  const opened = new WeakMap();
  const dealCard = (c, many, mixed) => {
    const card = el('section', 'zp-card'), top = el('div', 'zp-top'), d = c.deal;
    top.append(d ? Object.assign(link(d.name, d.url), { className: 'zp-name' }) : el('span', 'zp-name', c.name));
    if (d && mixed && OUT[d.outcome]) top.append(el('span', 'zp-badge ' + OUT[d.outcome][1], SIDE[d.outcome][0]));
    card.append(top);
    const meta = d ? [d.owner, d.stage, closed(d)].filter(Boolean).join(' \u00B7 ') : '';
    if (meta) card.append(el('p', 'zp-meta', meta.charAt(0).toUpperCase() + meta.slice(1)));
    if (!c.qs.length) { card.append(el('p', 'zp-none', 'No evidence from this deal.')); return card; }
    const list = el('div', 'zp-list'); card.append(list);
    const draw = () => {
      const all = !many || opened.get(c.qs[0]) || c.qs.length <= PER_CARD + 1;
      list.textContent = ''; (all ? c.qs : c.qs.slice(0, PER_CARD)).forEach((q) => list.append(moment(q)));
      if (!all) { const b = el('button', 'zp-more', 'Show ' + (c.qs.length - PER_CARD) + ' more'); b.type = 'button'; b.onclick = () => { opened.set(c.qs[0], true); draw(); const n = list.children[PER_CARD]; const f = n && n.querySelector('a'); (f || card.closest('.z-mbox').querySelector('button')).focus(); }; list.append(b); }
    };
    draw(); return card;
  };
  /* o: {title, label, tabs: [[label, key, deals]], state, view(state) -> {ids, extra, quotes, total, whole, deals, outcome, note}} */
  const sidePanel = (o) => {
    let cur = o.state || 'all';
    ZP.modal((b) => {
      const hd = el('header', 'zp-hd'), bar = el('div', 'zp-bar'), close = el('button', 'zp-close', 'Close'), h = el('h3', 'zp-title', o.title || 'Deals'),
        cnt = el('p', 'zp-count'), seg = el('div', 'zp-seg'), body = el('div', 'zp-body'), out = el('div', 'zp-cards'), ft = el('footer', 'zp-ft');
      let shown = STEP, find = null;
      h.id = 'z-mh'; close.type = 'button'; close.onclick = ZP.closeModal; cnt.setAttribute('aria-live', 'polite');
      seg.setAttribute('role', 'group'); seg.setAttribute('aria-label', 'Rep response');
      const draw = () => {
        const v = o.view(cur), qs = moments(v.quotes), by = new Map();
        v.ids.forEach((id) => { const d = deals[id] || (v.extra || {})[id]; if (d) by.set(id, { deal: d, qs: [] }); });
        qs.forEach((q) => {
          const d = deals[q.dealId], key = d ? q.dealId : '';
          if (!by.has(key)) by.set(key, { deal: d, name: q.callType === 'internal' ? 'Internal coaching' : q.call || 'Call', qs: [] });
          by.get(key).qs.push(q);
        });
        const cards = [...by.values()].sort((x, y) => (y.qs.length ? 1 : 0) - (x.qs.length ? 1 : 0));
        const listed = cards.filter((c) => c.deal).length, n = v.deals != null ? v.deals : listed, total = v.total > qs.length ? v.total : qs.length;
        const kinds = [...new Set(cards.filter((c) => c.deal).map((c) => c.deal.outcome))], one = v.outcome || (kinds.length === 1 ? kinds[0] : ''), chip = OUT[one] || OUT.all;
        bar.textContent = ''; bar.append(el('span', 'zp-badge ' + chip[1], chip[0]), close);
        cnt.textContent = [n || !total ? plural(n, 'deal') : '', total ? plural(total, 'call moment') : ''].filter(Boolean).join(' \u00B7 ');
        seg.textContent = '';
        (o.tabs || []).forEach((t) => { const s = el('button', '', t[0] + ' ' + t[2]); s.type = 'button'; s.dataset.state = t[1]; s.setAttribute('aria-pressed', String(t[1] === cur));
          s.onclick = () => { cur = t[1]; shown = STEP; draw(); seg.querySelector('[aria-pressed=true]').focus(); }; seg.append(s); });
        const want = find ? find.value.trim().toLowerCase() : '', hit = want ? cards.filter((c) => String(c.deal ? c.deal.name : c.name).toLowerCase().indexOf(want) >= 0) : cards;
        out.textContent = ''; out.dataset.state = cur;
        const tab = (o.tabs || []).find((t) => t[1] === cur);
        if (tab && cur !== 'all') out.append(el('h4', 'zp-h4', tab[0] + ' ' + plural(tab[2], 'deal')));
        if (v.note) out.append(el('p', 'zp-note', v.note));
        if (v.deals != null && listed && listed < v.deals) out.append(el('p', 'zp-note', listed + ' of ' + plural(v.deals, 'deal') + (listed === 1 ? ' is' : ' are') + ' listed.'));
        if (!hit.length) out.append(el('p', 'zp-empty', want ? 'No matches.' : v.whole === false ? 'No deals in this state.' : n ? 'No evidence.' : 'No deals.'));
        hit.slice(0, shown).forEach((c) => out.append(dealCard(c, cards.length > 1, !OUT[one])));
        const rest = hit.length - shown;
        if (rest > 0) { const m = el('button', 'zp-more', 'Show ' + Math.min(STEP, rest) + ' more (' + rest + ' left)'); m.type = 'button'; m.onclick = () => { shown += STEP; draw(); (out.querySelector(':scope > .zp-more') || close).focus(); }; out.append(m); }
        if (v.total > qs.length && qs.length) out.append(el('p', 'zp-note', 'Showing ' + qs.length + ' of ' + v.total + '.'));
        /* Footer: the exact deals in Pipeline review; a wider link says so in its own words. */
        ft.textContent = '';
        const ids = cards.filter((c) => c.deal && deals[c.deal.id]).map((c) => c.deal.id);
        let url = ZP.reportUrl(ids, v.outcome || ''), text = ids.length === 1 ? 'Open this deal in Pipeline review' : 'Open these ' + plural(ids.length, 'deal') + ' in Pipeline review';
        let tip = 'Open ' + plural(ids.length, 'deal') + ' in Zime Pipeline review';
        if (!url && ids.length === 1 && safe(deals[ids[0]].url)) url = deals[ids[0]].url;
        else if (!url && ids.length) url = byCompetitor();
        /* A link too long to name each deal is filtered by competitor instead: it does not hold exactly the listed deals. */
        if (url && ids.length > 1 && url.indexOf(encodeURIComponent('"deal_name"')) < 0) { text = 'Open all ' + plural(ids.length, 'deal') + ' in Pipeline review'; tip = 'Open all ' + plural(ids.length, 'deal') + ' in Zime Pipeline review'; }
        if (url && ids.length) { const a = link(text, url); a.className = 'zp-go'; a.title = tip; ft.append(a); }
        ft.hidden = !ft.children.length;
      };
      hd.append(bar, h, cnt); if ((o.tabs || []).length) hd.append(seg);
      if (o.size > 20) { find = el('input', 'zp-find'); find.type = 'search'; find.placeholder = 'Filter by deal name'; find.setAttribute('aria-label', 'Filter by deal name'); find.oninput = () => { shown = STEP; draw(); }; hd.append(find); }
      body.append(out); b.append(hd, body, ft); draw(); body.scrollTop = 0;
    }, 'dw');
  };
  /* Deals from a tile or a list line. With a row, its own call moments; without, every one the page holds. */
  ZP.dealsPanel = (title, ids, outcome, row) => {
    const has = {}; (ids || []).forEach((id) => { has[id] = 1; });
    const quotes = (row ? SIDES.flatMap((k) => (row[k] && row[k].quotes) || []) : allQuotes()).filter((q) => has[q.dealId]);
    /* A tile is named by what the page is about; its chip says which deals. */
    const name = /^(Won |Lost )?[Dd]eals$/.test(title || '') && D.subject && D.subject.name ? D.subject.name : title;
    sidePanel({ title: name, size: (ids || []).length, view: () => ({ ids: ids || [], quotes, outcome: outcome || '' }) });
  };
  /* Call moments of one deal, or of one call. */
  ZP.evidenceFor = (o) => moments(allQuotes().filter((q) => (o.url ? q.callUrl === o.url : (o.ids || []).indexOf(q.dealId) >= 0)));
  ZP.evidenceButton = (o) => {
    const n = ZP.evidenceFor(o).length, b = el('button', 'z-num', 'See evidence (' + n + ')');
    b.type = 'button'; b.setAttribute('aria-haspopup', 'dialog');
    b.onclick = () => sidePanel({ title: o.title, view: () => ({ ids: o.ids || [], quotes: ZP.evidenceFor(o), deals: (o.ids || []).length || null }) });
    return b;
  };
  ZP.changedPanel = (changed) => {
    const extra = {}; (changed || []).forEach((c) => { extra[c.id] = { id: c.id, name: c.name, outcome: c.now, url: (deals[c.id] || {}).url }; });
    const ids = Object.keys(extra), quotes = allQuotes().filter((q) => extra[q.dealId]);
    sidePanel({ title: 'Changed deals', size: ids.length, view: () => ({ ids, extra, quotes }) });
  };
  ZP.panel = (r, side, state) => {
    const x = r[side] || {}, f = x.rep && x.rep.followed, split = splitOf(x), quotes = x.quotes || [];
    const tabs = f ? [['All', 'all', x.deals || 0]].concat(FOL.map((s) => [s[0], s[1], f[s[1]] || 0])) : [];
    sidePanel({
      title: r.title || '', tabs, state: tabs.some((t) => t[1] === state) ? state : 'all', size: x.deals || 0,
      view: (cur) => {
        const none = cur !== 'all' && !(f && f[cur]), whole = !none && (cur === 'all' || !split), ids = none ? [] : whole ? x.dealIds || [] : split[cur], has = {};
        ids.forEach((id) => { has[id] = 1; });
        const tab = tabs.find((t) => t[1] === cur);
        return { ids, outcome: side, whole, quotes: whole ? quotes : quotes.filter((q) => has[q.dealId]), total: whole ? x.quoteTotal : 0,
          deals: cur === 'all' ? x.deals || 0 : split || none ? tab[2] : null, note: cur !== 'all' && !split && !none ? 'Deals are not split by state for this row.' : '' };
      },
    });
  };
  const head = (b, t, p) => { const h = el('h3', '', t); h.id = 'z-mh'; b.append(h); if (p) b.append(el('p', '', p)); const out = el('div'); b.append(out); return out; };
  const acts = (b, list) => { const a = el('div', 'z-acts'); list.forEach((x) => a.append(x)); b.append(a); return a; };
  const put = (out, t) => { out.textContent = ''; if (t) out.append(el('p', '', t)); };
  const copyBtn = (text, label) => { const c = btn(label, 'pri', () => { try { navigator.clipboard.writeText(text).then(() => { c.textContent = 'Copied'; }, () => { c.textContent = 'Select the text and copy it'; }); } catch (e) { c.textContent = 'Select the text and copy it'; } }); return c; };

  /* Data on screen */
  function load(d) {
    if (d !== D) { Object.keys(D).forEach((k) => { delete D[k]; }); Object.assign(D, d); }
    /* The text each learning line had when this page was built, to tell an edited line. A page read from Zime carries
       the first wording as original. */
    built = {}; ZP.lines().forEach((x) => { const g = x.line; if (g.original != null && g.original !== g.text) { built[g.id] = g.original; g.edited = true; } else if (!g.edited) built[g.id] = g.text; });
    deals = {}; (D.deals || []).forEach((x) => { deals[x.id] = x; });
    findTwins();
    /* Zime sends deal and call links as paths when it does not know its own address. With links.base they become
       full links; without it they stay paths and are shown as text. */
    if (base()) { (D.deals || []).forEach((x) => { x.url = abs(x.url) || x.url; }); (D.sections || []).forEach((s) => (s.rows || []).forEach((r) => SIDES.forEach((k) => ((r[k] && r[k].quotes) || []).forEach((q) => { q.callUrl = abs(q.callUrl) || q.callUrl; })))); }
  }
  function banner(n) {
    let b = document.getElementById('z-banner'); if (b) b.remove(); if (!n) return;
    b = el('div', 'z-banner', 'Showing version ' + n + '.'); b.id = 'z-banner'; b.append(btn('Back to current', 'sm', () => show(null).catch((e) => ZP.say(ZP.err(e), 'err'))));
    (document.querySelector('main') || document.body).prepend(b);
  }
  async function show(versionId, note) {
    const d = await Z.get({ versionId });
    if (!d || !d.sections) throw fail({ message: 'Zime sent no page' });
    load(d); viewing = versionId; O.render(); banner(versionId && D.version ? D.version.number : 0);
    ZP.say(note || '', note ? 'ok' : '');
  }
  ZP.sync = async () => {
    if (!mcp || viewing || document.querySelector('.z-ln textarea')) return;
    const d = await Z.get({ lines: true }); if (!d || !d.sections) return;
    if (d.version && D.version && D.version.id && d.version.id !== D.version.id) { await show(null); return; }
    const mark = () => JSON.stringify([D.version, ZP.lines().map((x) => [x.line.status, x.line.by, x.line.text, !!x.line.edited])]), was = mark();
    if (d.version) D.version = d.version;
    settle(ZP.lines(d.sections).map((x) => x.line));
    if (mark() !== was) soft();
  };
  /* Draw the review state again where it stands: open quotes, open lists and the scroll place stay as they are. */
  function soft() {
    ZP.head(); document.querySelectorAll('.z-ln').forEach((b) => { if (b.zDraw && !b.querySelector('textarea')) b.zDraw(); }); live.forEach((f) => f());
    ['b-refresh', 'b-hist', 'b-publish'].forEach((id) => { const b = document.getElementById(id), why = wait || !mcp ? ZP.why() : ''; if (b) { b.disabled = !!why; b.title = why; } });
  }

  /* Version history (D23) */
  function history() {
    ZP.modal(async (b) => {
      const out = head(b, 'Version history'), box = el('div'); b.append(box); acts(b, [btn('Close', '', ZP.closeModal)]);
      put(out, 'Loading versions...');
      const run = async (t, fn) => { put(box, t); try { await fn(); } catch (e) { put(box, ZP.err(e)); } };
      try {
        const list = await Z.versions(); put(out, list.length ? '' : 'Zime has no versions of this ' + ZP.doc + ' yet.');
        list.forEach((v, i) => {
          const row = el('div', 'z-vrow'), m = el('div'), a = el('div', 'z-rv'), prev = list[i + 1], shown = D.version && D.version.id === v.id;
          m.append(el('div', '', v.summary || ''), el('small', '', [STATE[v.state] || v.state, v.by, ZP.fmtDate(v.at), shown ? 'shown' : ''].filter(Boolean).join(', ')));
          if (!shown) a.append(btn('View', 'sm', () => run('Loading...', async () => { await show(i ? v.id : null); ZP.closeModal(); })));
          if (prev) a.append(btn('Compare with v' + prev.number, 'sm', () => run('Comparing...', async () => {
            const d = await Z.diff({ versionId: v.id, baseId: prev.id }), w = el('div', 'z-df'); box.textContent = '';
            w.append(el('b', '', 'Version ' + prev.number + ' to version ' + v.number + ': ' + d.added.length + ' added, ' + d.removed.length + ' removed, ' + d.changed.length + ' changed, ' + d.unchanged + ' unchanged'));
            /* A changed line shows its whole text before and after, wrapped. */
            const titles = {}; D.sections.forEach((s) => s.rows.forEach((r) => { titles[r.id] = r.title; }));
            const item = (t) => {
              if (typeof t === 'string') return el('li', '', t);
              const li = el('li', 'z-ch'), name = titles[t.rowId] && t.what !== 'Title' ? titles[t.rowId] + ': ' : '';
              li.append(el('b', '', name + t.what));
              [[t.after ? 'Before' : 'Removed', t.before], [t.before ? 'After' : 'Added', t.after]].forEach((y) => { if (!y[1]) return; const p = el('p'); p.append(el('span', 'z-lh', y[0]), document.createTextNode(y[1])); li.append(p); });
              return li;
            };
            [['Added', d.added], ['Removed', d.removed], ['Changed', d.changed]].forEach((x) => { if (!x[1].length) return; const ul = el('ul'); x[1].slice(0, 40).forEach((t) => ul.append(item(t))); w.append(el('div', '', x[0]), ul); });
            box.append(w);
          })));
          if (i) a.append(btn('Restore', 'sm', () => {
            put(box, 'Restore version ' + v.number + '? This makes a new version with the same content. Nothing is deleted.');
            acts(box, [btn('Restore version ' + v.number, 'pri sm', () => run('Restoring...', async () => { await Z.restore({ versionId: v.id }); await show(null, 'Restored version ' + v.number + ' as a new version.'); ZP.closeModal(); })), btn('Cancel', 'sm', () => put(box, ''))]);
          }));
          row.append(el('span', 'z-tag' + (i ? '' : ' ok'), 'v' + v.number), m, a); out.append(row);
        });
      } catch (e) { put(out, ZP.err(e)); }
    }, true);
  }

  /* Publish (D21) */
  function publish() {
    const doc = ZP.doc, whole = D.kind === 'learning_path', said = (e) => (fail(e).case === 'no_right' ? ADMIN : ZP.err(e));
    if (viewing) { ZP.say('Go back to the current version to publish.', 'err'); return; }
    ZP.modal(async (b) => {
      const out = head(b, 'Publish this ' + doc + ' to reps?'), go = btn('Publish' + (D.version && D.version.number ? ' v' + D.version.number : ''), 'pri', null), a = acts(b, [go, btn(whole ? 'Cancel' : 'Keep reviewing', '', ZP.closeModal)]);
      go.disabled = true; put(out, 'Checking with Zime...');
      try {
        const pre = await Z.publish({ confirm: false }), c = Object.assign({ approved: 0, pending: 0, rejected: 0 }, pre.counts);
        put(out, whole ? 'The whole learning path is published. It has no review step.'
          : c.approved + c.pending + c.rejected === 0 ? 'Version ' + ((D.version && D.version.number) || '') + ' has no suggestions to review. Reps see the ' + doc + ' as it is.'
          : 'Version ' + ((D.version && D.version.number) || '') + ': ' + c.approved + ' approved, ' + c.pending + ' pending, ' + c.rejected + ' rejected. Reps see the ' + doc + ' with the approved lines. Suggestions not reviewed or rejected are left out.');
        out.append(el('p', '', 'Reps find it in ' + (pre.where || 'Zime Documents') + '.' + (pre.replaces ? ' It replaces the one published before.' : '')));
        go.disabled = false;
        go.onclick = async () => {
          go.disabled = true; put(out, 'Publishing...');
          try {
            const r = await Z.publish({ confirm: true }); if (D.version) Object.assign(D.version, { state: 'published', changedSincePublish: false });
            put(out, 'Published. Reps now see this ' + doc + '.'); if (safe(r.url)) out.append(link('Open in Zime', r.url));
            a.textContent = ''; a.append(btn('Close', '', ZP.closeModal)); O.render();
          } catch (e) { put(out, said(e)); go.disabled = false; }
        };
      } catch (e) { put(out, said(e)); go.remove(); }
    });
  }

  /* Refresh (D20) */
  ZP.pollMs = 5000;
  function refresh() {
    const doc = ZP.doc;
    if (viewing) { ZP.say('Go back to the current version to refresh.', 'err'); return; }
    ZP.modal(async (b) => {
      const out = head(b, 'Refresh this ' + doc), a = acts(b, [btn('Close', '', ZP.closeModal)]);
      put(out, 'Checking Zime for new data...');
      try {
        const n = await Z.newData(), since = ZP.fmtDate(n.since), p = el('p', '', 'Since ' + since + ': ');
        if (n.upToDate) { put(out, 'Nothing new since ' + since + '. This ' + doc + ' is up to date.'); return; }
        out.textContent = '';
        const bits = [];
        if (n.calls) bits.push(ZP.num(n.calls, 'new call', n.callItems));
        if (n.dealsChanged) { const c = el('button', 'z-num', plural(n.dealsChanged, 'deal') + ' changed'); c.type = 'button'; c.setAttribute('aria-haspopup', 'dialog'); c.title = 'Open the deals and evidence';
          c.onclick = () => ZP.changedPanel(n.changed); bits.push(c); }
        if (n.dealsNew) bits.push(document.createTextNode(plural(n.dealsNew, 'new deal')));
        if (n.document) bits.push(document.createTextNode('document changed'));
        bits.forEach((x, i) => p.append(x, document.createTextNode(i < bits.length - 1 ? ', ' : '.')));
        if (bits.length) out.append(p);
        if (n.calls == null) out.append(el('p', '', 'New calls cannot be counted for this subject: ' + (n.reason || 'Zime has no tag for it in call data') + '. An update still reads them.'));
        if (D.kind !== 'battle_card') {
          const cmd = 'Refresh my ' + O.title() + '. Kind: ' + D.kind + '. Version id: ' + (vid() || 'none') + '. Read only what is new since ' + n.since + ', keep the row ids, update the same page and say what changed.';
          out.append(el('p', '', 'The update runs in your Claude chat. Claude tells you the cost and waits for your yes. ' + (D.kind === 'learning_path' ? 'Rows are kept' : 'Rows and approvals are kept') + ', and the result is saved as a new version.'), el('pre', '', cmd));
          a.prepend(copyBtn(cmd, 'Copy update steps')); return;
        }
        const plan = await Z.build({ confirm: false }), short = plan.credits != null && plan.available != null && plan.available < plan.credits;
        if (short) { out.append(el('p', '', 'This update can use up to ' + plural(plan.credits, 'credit') + ' and you have ' + plan.available + ' available. Nothing was built or charged. Ask your admin for more credits.')); return; }
        out.append(el('p', '', (plan.credits != null ? 'The update uses up to ' + plural(plan.credits, 'credit') + (plan.available != null ? '. You have ' + plural(plan.available, 'credit') + ' available' : '') + '. ' : 'The update reads ' + [plan.deals != null ? plural(plan.deals, 'deal') : '', plan.calls != null ? plural(plan.calls, 'call') : ''].filter(Boolean).join(' and ') + '. The cost depends on the questions asked. ') + 'Rows and approvals are kept, and the result is saved as a new version.'));
        const go = btn('Update now', 'pri', async () => {
          go.disabled = true; put(out, 'Updating. This can take a few minutes. Keep this page open.');
          try {
            const job = await Z.build({ confirm: true }); let s = {};
            for (let i = 0; i < 240 && !s.done && !s.failed; i += 1) { await new Promise((r) => setTimeout(r, ZP.pollMs)); s = await Z.status({ versionId: job.versionId }); }
            if (!s.done || s.failed) throw fail({ message: s.failed ? 'the update failed' : 'the update is still running. Press Refresh again later' });
            await show(null); ZP.closeModal();
            const v = await Z.versions().then((l) => l.find((x) => x.id === vid()), () => null);
            ZP.say('Updated to version ' + ((D.version && D.version.number) || '') + (v && v.summary ? ': ' + v.summary.replace(/([^.!?])$/, '$1.') : '.'), 'ok');
          } catch (e) { put(out, ZP.err(e)); go.disabled = false; }
        });
        a.prepend(go);
      } catch (e) { put(out, ZP.err(e)); }
    });
  }

  /* Export (D22): the parts of the document the three templates write, then the preview and the three writers. The
     file reads as a document a seller can hand over: a cover, contents and one headed section per subject. It never
     holds deal names, call quotes or links, deal or follow counts, review status or a writer's notes to themselves. */
  ZP.clean = (s) => String(s == null ? '' : s)
    .replace(/\[[^\]]*\b(verify|unverified|todo|tbd|internal note)\b[^\]]*\]/gi, (m) => (/paraphras/i.test(m) ? '(paraphrased)' : ''))
    .replace(/\s*\([^()]*\bgates? full quote text\b[^()]*\)/gi, '').replace(/\((verify|todo|tbd|internal note)\b[^()]*\)/gi, '')
    .replace(/\s+/g, ' ').replace(/([a-z)]):(?=[A-Z])/g, '$1: ').replace(/\)(?=[A-Z])/g, ') ').replace(/ -(?=[A-Z])/g, ' - ').replace(/\s+[-\u2013\u2014]\s*\)/g, ')').trim();
  /* The approved suggestions of a row, as their words. */
  ZP.approved = (r) => SIDES.flatMap((k) => (r[k] && r[k].learning) || []).concat(r.learning || []).filter((g) => g.status === 'approved').map((g) => ZP.clean(g.text)).filter(Boolean);
  ZP.coverBlocks = (title, sub, company, builtAt) => [{ k: 'cover', title, sub, by: [company, String(builtAt || '').slice(0, 4)].filter(Boolean).join(' | ') }, { k: 'toc' }];

```



&nbsp;