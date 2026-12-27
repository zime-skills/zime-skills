A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```html
    .replace(/\s+/g, ' ').replace(/([a-z)]):(?=[A-Z])/g, '$1: ').replace(/\)(?=[A-Z])/g, ') ').replace(/ -(?=[A-Z])/g, ' - ').replace(/\s+[-\u2013\u2014]\s*\)/g, ')').trim();
  /* The approved suggestions of a row, as their words. */
  ZP.approved = (r) => SIDES.flatMap((k) => (r[k] && r[k].learning) || []).concat(r.learning || []).filter((g) => g.status === 'approved').map((g) => ZP.clean(g.text)).filter(Boolean);
  ZP.coverBlocks = (title, sub, company, builtAt) => [{ k: 'cover', title, sub, by: [company, String(builtAt || '').slice(0, 4)].filter(Boolean).join(' | ') }, { k: 'toc' }];
  /* A section is written only when it holds something. */
  ZP.section = (B, title, body) => { if (body.length) B.push({ k: 'h2', t: title }, ...body); };
  /* Words Zime wrote go in only when they name no deal and repeat no call quote. The user's own document is never
     filtered: the templates do not pass its lines through here. */
  const flat = (t) => String(t || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  ZP.sayable = () => {
    const names = (D.deals || []).flatMap((d) => [d.name, String(d.name || '').split(/\s+[-|:]\s+/)[0]]).filter((n) => n && n.length > 2);
    const said = [];
    const walk = (o) => {
      if (!o || typeof o !== 'object') return;
      if (typeof o.text === 'string' && (o.speaker || o.callUrl) && flat(o.text).length > 24) said.push(flat(o.text));
      Object.values(o).forEach(walk);
    };
    walk(D);
    const named = names.map((n) => new RegExp('(^|[^\\p{L}\\p{N}])' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\p{L}\\p{N}])', 'u'));
    return (t) => { const c = ZP.clean(t); if (!c || named.some((x) => x.test(c))) return ''; const f = flat(c); return said.some((q) => f.indexOf(q) >= 0) ? '' : c; };
  };
  /* A row's public pages. A link into a call or a deal is never one. */
  ZP.webLinks = (r) => (r.links || []).filter((l) => ZP.safe(l.url) && !/\/\/app\.zime\.ai\/|\/(recordings|calls)\//i.test(l.url)).map((l) => ({ label: l.label || l.url.split('/')[2], url: l.url }));
  /* Rows as the document says them. entry(row) gives null or {head, said, adds, links}: said are plain lines, adds are
     approved suggestions. With columns, the rows are a table and the public findings follow as bullets. Two columns are the
     head and the words; with three, x.heard (what buyers say) is the middle one. */
  ZP.docRows = (rows, entry, columns) => {
    const B = [], items = rows.map((r) => ({ r, x: entry(r) })).filter((i) => i.x);
    const tabled = columns ? items.filter((i) => i.r.source !== 'web') : [];
    const three = !!columns && columns.length === 3;
    if (tabled.length) B.push({ k: 'table', head: columns, w: three ? [24, 28, 48] : [32, 68], rows: tabled.map((i) => {
      const x = i.x, cell = x.said.map((t) => ({ t })).concat(x.adds.map((t) => ({ t, add: true })), x.links.map((l) => ({ t: l.label, url: l.url })));
      const or = (c) => (c.length ? c : [{ t: 'N/A' }]);
      return [[{ t: x.head, b: true }]].concat(three ? [or((x.heard || []).map((t) => ({ t })))] : [], [or(cell)]);
    }) });
    items.filter((i) => tabled.indexOf(i) < 0).forEach((i) => {
      const x = i.x, stop = (t) => t.replace(/([^.!?:"')\]])$/, '$1.'), body = x.said.length > 1 ? x.said.map(stop).join(' ') : x.said[0] || '';
      const more = body ? x.adds : x.adds.slice(1), t = body || x.adds[0] || '';
      B.push({ k: 'li', lead: t ? x.head : '', t: t || x.head, add: !body && x.adds.length > 0, links: x.links, more });
    });
    return B;
  };
  /* The export: one list of blocks from the page, a preview of it that can be edited, and three writers of what the
     preview shows. A block is {k, ...}: cover {title, sub, by}, toc, h1, h2, h3, p, q {t, url}, li {lead, t, url, links,
     more} and table {head, rows, w}. A table cell is a text, or a list of parts {t, b, add, url}. add and more mark
     approved suggestions. Edits and removals change only this list, never the page or what Zime stores. */
  const str = (v) => String(v === undefined || v === null ? '' : v);
  const partsIn = (c) => (Array.isArray(c) ? c : [{ t: str(c) }]).filter((p) => str(p.t).trim());
  const EXT = { docx: 'Word', pdf: 'PDF', md: 'Markdown' };
  let EX = null;
  /* The list is made again when the page holds something else than it did; until then the edits stay. */
  function fresh() {
    const source = JSON.stringify(O.blocks());
    if (!EX || EX.source !== source) {
      EX = { source, B: JSON.parse(source), fmt: (EX && EX.fmt) || 'docx', off: (EX && EX.off) || {}, edits: 0, removed: 0, changed: new WeakMap() };
      EX.B.forEach((b) => { if (b.k === 'h2') b.sec = b.t; });
    }
    return EX;
  }
  /* What the preview shows and the files hold: without the unchecked sections and the removed lines. */
  function output() {
    const B = []; let on = true;
    EX.B.forEach((b) => {
      if (b.k === 'h2') on = !EX.off[b.sec];
      if (!on || b.gone) return;
      if (b.k === 'table') { const rows = b.rows.filter((r) => !r.gone); if (rows.length) B.push(Object.assign({}, b, { rows, all: b.rows })); return; }
      if (b.k === 'li' ? !(str(b.t) || str(b.lead)).trim() : /^(h1|h2|h3|p|q)$/.test(b.k) && !str(b.t).trim()) return;
      B.push(b);
    });
    return B.map((b) => (b.k === 'toc' ? { k: 'toc', items: B.filter((x) => x.k === 'h2').map((x) => x.t) } : b));
  }
  const runningTitle = (B) => (B[0] && B[0].k === 'cover' ? B[0].title + ': ' + B[0].sub : str(O.title()));

  /* Markdown */
  function toMd(B) {
    const cellMd = (c) => partsIn(c).map((p) => (p.url && safe(p.url) ? '[' + p.t + '](' + p.url + ')' : p.b ? '**' + p.t + '**' : str(p.t)).replace(/\|/g, '\\|').replace(/\s*\n\s*/g, ' ')).join('<br>');
    const out = []; let inList = false;
    B.forEach((b) => {
      let s;
      if (b.k === 'cover') s = '# ' + b.title + ': ' + b.sub + '\n\n' + b.by;
      else if (b.k === 'toc') s = '## Contents\n\n' + b.items.map((x, i) => (i + 1) + '. ' + x).join('\n');
      else if (b.k === 'table') s = [b.head.map(cellMd), b.head.map(() => '---')].concat(b.rows.map((r) => r.map(cellMd))).map((r) => '| ' + r.join(' | ') + ' |').join('\n');
      else {
        const t = b.url && safe(b.url) ? '[' + b.t + '](' + b.url + ')' : str(b.t);
        s = ({ h1: '# ', h2: '## ', h3: '### ', li: '- ', q: '> ' }[b.k] || '') + (b.lead ? '**' + b.lead + ':** ' : '') + t
          + (b.links || []).map((l) => ' ([' + l.label + '](' + l.url + '))').join('') + (b.more || []).filter(Boolean).map((m) => '\n  - ' + m).join('');
      }
      if (b.k === 'li' && inList) out[out.length - 1] += '\n' + s; else out.push(s);
      inList = b.k === 'li';
    });
    return out.join('\n\n') + '\n';
  }

  /* Word: a zip of XML files, stored without compression. */
  function zip(files) {
    const T = []; for (let n = 0; n < 256; n += 1) { let c = n; for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; T[n] = c >>> 0; }
    const crc = (u) => { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i += 1) c = T[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
    const enc = new TextEncoder(), parts = [], dir = []; let at = 0;
    const rec = (sig, nums, name) => { const u = new Uint8Array(4 + nums.reduce((n, x) => n + x[0], 0) + name.length), v = new DataView(u.buffer); let o = 4; v.setUint32(0, sig, true); nums.forEach((x) => { if (x[0] === 2) v.setUint16(o, x[1], true); else v.setUint32(o, x[1], true); o += x[0]; }); u.set(name, o); return u; };
    files.forEach((f) => {
      const name = enc.encode(f[0]), data = enc.encode(f[1]), sum = crc(data), mid = [[2, 20], [2, 0x0800], [2, 0], [2, 0], [2, 0x21], [4, sum], [4, data.length], [4, data.length], [2, name.length], [2, 0]];
      parts.push(rec(0x04034b50, mid, name), data);
      dir.push(rec(0x02014b50, [[2, 20]].concat(mid, [[2, 0], [2, 0], [2, 0], [4, 0], [4, at]]), name));
      at += 30 + name.length + data.length;
    });
    const dirLen = dir.reduce((n, u) => n + u.length, 0);
    const all = parts.concat(dir, [rec(0x06054b50, [[2, 0], [2, 0], [2, files.length], [2, files.length], [4, dirLen], [4, at], [2, 0]], new Uint8Array(0))]);
    const out = new Uint8Array(all.reduce((n, u) => n + u.length, 0)); let o = 0; all.forEach((u) => { out.set(u, o); o += u.length; });
    return out;
  }
  function toDocx(B) {
    const esc = (s) => str(s).replace(/[\x00-\x08\x0B\x0C\x0E-\x1F\uFFFE\uFFFF]/g, '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    const X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', P = 'http://schemas.openxmlformats.org/';
    const W = 'xmlns:w="' + P + 'wordprocessingml/2006/main" xmlns:r="' + P + 'officeDocument/2006/relationships"';
    const links = [];
    const run = (t, rp) => '<w:r>' + (rp ? '<w:rPr>' + rp + '</w:rPr>' : '') + str(t).split('\n').map((x) => '<w:t xml:space="preserve">' + esc(x) + '</w:t>').join('<w:br/>') + '</w:r>';
    const linked = (t, url, rp) => { if (!safe(url)) return run(t, rp); links.push(url); return '<w:hyperlink r:id="l' + links.length + '">' + run(t, (rp || '') + '<w:color w:val="1D4ED8"/><w:u w:val="single"/>') + '</w:hyperlink>'; };
    const para = (style, inner, extra) => '<w:p><w:pPr>' + (style ? '<w:pStyle w:val="' + style + '"/>' : '') + (extra || '') + '</w:pPr>' + inner + '</w:p>';
    const cover = B[0] && B[0].k === 'cover';
    const table = (b) => {
      const widths = (b.w || b.head.map(() => 100 / b.head.length)).map((p) => Math.floor(9638 * p / 100));
      const tc = (inner, i, fill) => '<w:tc><w:tcPr><w:tcW w:w="' + widths[i] + '" w:type="dxa"/>' + (fill ? '<w:shd w:val="clear" w:color="auto" w:fill="' + fill + '"/>' : '') + '</w:tcPr>' + inner + '</w:tc>';
      return '<w:tbl><w:tblPr><w:tblStyle w:val="Grid"/><w:tblW w:w="9638" w:type="dxa"/><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>' + widths.map((w) => '<w:gridCol w:w="' + w + '"/>').join('') + '</w:tblGrid>'
        + '<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' + b.head.map((h, i) => tc(para('Cell', run(h, '<w:b/><w:color w:val="FFFFFF"/>')), i, '0A7CC4')).join('') + '</w:tr>'
        + b.rows.map((r) => '<w:tr><w:trPr><w:cantSplit/></w:trPr>' + b.head.map((h, i) => tc(partsIn(r[i]).map((p) => para('Cell', linked(p.t, p.url, p.b ? '<w:b/>' : ''))).join('') || para('Cell', ''), i)).join('') + '</w:tr>').join('') + '</w:tbl>' + para('', '');
    };
    const body = B.map((b) => {
      if (b.k === 'cover') return para('Title', run(b.title), '<w:spacing w:before="3600"/>') + para('Title', run(b.sub)) + para('Subtitle', run(b.by)) + '<w:p><w:r><w:br w:type="page"/></w:r></w:p>';
      if (b.k === 'toc') return para('Heading1', run('Contents')) + b.items.map((t, i) => para('', run((i + 1) + '.  ' + t))).join('');
      if (b.k === 'table') return table(b);
      const text = linked(b.t, b.url);
      if (b.k === 'li') return para('Bullet', (b.lead ? run(b.lead + ': ', '<w:b/>') : '') + text + (b.links || []).map((l) => run(' ') + linked(l.label, l.url)).join(''), '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>')
        + (b.more || []).filter(Boolean).map((m) => para('Bullet', run(m), '<w:ind w:left="720"/>')).join('');
      return para({ h1: 'Title', h2: 'Heading1', h3: 'Heading2', q: 'Quote' }[b.k] || '', text);
    }).join('');
    const st = (id, name, rp, pp) => '<w:style w:type="paragraph" w:styleId="' + id + '"><w:name w:val="' + name + '"/>' + (id === 'Normal' ? '' : '<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>') + '<w:pPr>' + pp + '</w:pPr><w:rPr>' + rp + '</w:rPr></w:style>';
    const bd = ['top', 'left', 'bottom', 'right', 'insideH', 'insideV'].map((s) => '<w:' + s + ' w:val="single" w:sz="4" w:space="0" w:color="D8DDE3"/>').join('');
    const mar = ['top', 'left', 'bottom', 'right'].map((s, i) => '<w:' + s + ' w:w="' + (i % 2 ? 100 : 60) + '" w:type="dxa"/>').join('');
    const styles = X + '<w:styles ' + W + '><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="21"/></w:rPr></w:rPrDefault></w:docDefaults>'
      + st('Normal', 'Normal', '', '<w:spacing w:after="120" w:line="264" w:lineRule="auto"/>') + st('Title', 'Title', '<w:color w:val="0A7CC4"/><w:sz w:val="' + (cover ? 64 : 40) + '"/>', '<w:spacing w:after="0"/>') + st('Subtitle', 'Subtitle', '<w:color w:val="6B7280"/><w:sz w:val="28"/>', '<w:spacing w:before="360"/>')
      + st('Heading1', 'heading 1', '<w:b/><w:color w:val="0A7CC4"/><w:sz w:val="32"/>', '<w:keepNext/><w:spacing w:before="480" w:after="200"/><w:outlineLvl w:val="0"/>') + st('Heading2', 'heading 2', '<w:b/><w:sz w:val="24"/>', '<w:keepNext/><w:spacing w:before="240"/><w:outlineLvl w:val="1"/>')
      + st('Bullet', 'List Bullet', '', '<w:spacing w:after="80"/>') + st('Quote', 'Quote', '<w:i/><w:color w:val="6B7280"/>', '<w:ind w:left="720"/>') + st('Cell', 'Table Text', '<w:sz w:val="17"/>', '<w:spacing w:after="40" w:line="240" w:lineRule="auto"/>')
      + '<w:style w:type="table" w:styleId="Grid"><w:name w:val="Table Grid"/><w:tblPr><w:tblBorders>' + bd + '</w:tblBorders><w:tblCellMar>' + mar + '</w:tblCellMar></w:tblPr></w:style></w:styles>';
    const numbering = X + '<w:numbering ' + W + '><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="\u2022"/><w:pPr><w:ind w:left="360" w:hanging="240"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>';
    const header = X + '<w:hdr ' + W + '>' + para('', run(runningTitle(B), '<w:color w:val="6B7280"/><w:sz w:val="16"/>'), '<w:jc w:val="right"/>') + '</w:hdr>';
    const footer = X + '<w:ftr ' + W + '><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:fldSimple w:instr=" PAGE ">' + run('1') + '</w:fldSimple></w:p></w:ftr>';
    const R = P + 'officeDocument/2006/relationships/', CT = 'application/vnd.openxmlformats-officedocument.wordprocessingml.';
    const rel = (id, type, target, ext) => '<Relationship Id="' + id + '" Type="' + R + type + '" Target="' + esc(target) + '"' + (ext ? ' TargetMode="External"' : '') + '/>';
    const part = (p, t) => '<Override PartName="/word/' + p + '.xml" ContentType="' + CT + t + '+xml"/>';
    const doc = X + '<w:document ' + W + '><w:body>' + body + '<w:sectPr><w:headerReference w:type="default" r:id="hd"/><w:footerReference w:type="default" r:id="ft"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="567" w:footer="567" w:gutter="0"/>' + (cover ? '<w:titlePg/>' : '') + '</w:sectPr></w:body></w:document>';
    return zip([
      ['[Content_Types].xml', X + '<Types xmlns="' + P + 'package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>' + part('document', 'document.main') + part('styles', 'styles') + part('numbering', 'numbering') + part('header1', 'header') + part('footer1', 'footer') + '</Types>'],
      ['_rels/.rels', X + '<Relationships xmlns="' + P + 'package/2006/relationships">' + rel('d', 'officeDocument', 'word/document.xml') + '</Relationships>'],
      ['word/_rels/document.xml.rels', X + '<Relationships xmlns="' + P + 'package/2006/relationships">' + rel('s', 'styles', 'styles.xml') + rel('n', 'numbering', 'numbering.xml') + rel('hd', 'header', 'header1.xml') + rel('ft', 'footer', 'footer1.xml') + links.map((u, i) => rel('l' + (i + 1), 'hyperlink', u, true)).join('') + '</Relationships>'],
      ['word/styles.xml', styles], ['word/numbering.xml', numbering], ['word/header1.xml', header], ['word/footer1.xml', footer], ['word/document.xml', doc]]);
  }

  /* PDF. The built-in fonts hold Latin characters only. */
  const pdfText = (v) => str(v).replace(/[\u2018\u2019\u2032]/g, "'").replace(/[\u201C\u201D\u2033]/g, '"').replace(/[\u2013\u2014\u2212]/g, '-').replace(/\u2026/g, '...').replace(/\u2122/g, '(TM)').replace(/[\u00A0\u2009\u202F]/g, ' ').replace(/\u2022/g, '-')
    .replace(/\u2265/g, '>=').replace(/\u2264/g, '<=').replace(/\u2192/g, '->').replace(/\u2605/g, ' stars').replace(/[^\x09\x0A\x20-\x7E\u00A1-\u00FF]/g, '?');
  function toPdf(B) {
    const doc = new window.jspdf.jsPDF({ unit: 'pt', format: 'a4' });
    const W = doc.internal.pageSize.getWidth(), H = doc.internal.pageSize.getHeight(), M = 40, CW = W - 2 * M, TOP = 52, BOT = 44;
    const INK = [31, 41, 55], BODY = [75, 85, 99], MUTED = [107, 114, 128], LINE = [209, 213, 219], BLUE = [10, 124, 196], LINK = [29, 78, 216], WHITE = [255, 255, 255];
    const ST = { h1: { s: 20, b: 1, c: INK }, h2: { s: 16, b: 1, c: BLUE, gap: 18, keep: 60 }, h3: { s: 11, b: 1, c: INK, gap: 10, keep: 40 }, p: { s: 9.5, c: BODY, gap: 4 }, li: { s: 9.5, c: BODY, gap: 3, i: 10 }, q: { s: 9, c: MUTED, gap: 3, i: 18 } };
    let y = TOP;
    const text = (t, p, url) => {
      const x = M + (p.i || 0), lh = p.s * 1.38;
      doc.setFont('helvetica', p.b ? 'bold' : 'normal'); doc.setFontSize(p.s); doc.setTextColor.apply(doc, url ? LINK : p.c);
      doc.splitTextToSize(pdfText(t), CW - (p.i || 0)).forEach((l) => {
        if (y + lh > H - BOT) { doc.addPage(); y = TOP; }
        doc.text(l, x, y, { baseline: 'top' }); if (url && safe(url)) doc.link(x, y, doc.getTextWidth(l), lh, { url }); y += lh;
      });
    };
    const room = (h) => { if (y + h > H - BOT) { doc.addPage(); y = TOP; } };
    /* A cell of parts is wrapped here, so that the title lines can be drawn bold: autoTable styles a whole cell only. */
    const PAD = 5, SIZE = 8.5, LH = SIZE * 1.15;
    const cellFor = (c, width) => {
      const parts = partsIn(c);
      if (!parts.some((p) => p.b || p.url)) return pdfText(parts.map((p) => p.t).join('\n'));
      if (parts.every((p) => p.b)) return { content: pdfText(parts.map((p) => p.t).join('\n')), styles: { fontStyle: 'bold', textColor: INK } };
      const bold = [], urls = {}, lines = [];
      doc.setFontSize(SIZE);
      parts.forEach((p) => {
        doc.setFont('helvetica', p.b ? 'bold' : 'normal');
        doc.splitTextToSize(pdfText(p.t), width - 2 * PAD).forEach((l) => { lines.push(l); if (p.b) bold.push(l); if (p.url && safe(p.url)) urls[l] = p.url; });
      });
      return { content: lines.join('\n'), marked: { bold, urls } };
    };
    /* The height a table needs to start: its heading row and its first row, which is never cut. */
    const startOf = (t) => {
      doc.setFont('helvetica', 'normal'); doc.setFontSize(SIZE);
      const widths = (t.w || t.head.map(() => 100 / t.head.length)).map((p) => CW * p / 100);
      const lines = (c, i) => partsIn(c).reduce((n, p) => n + doc.splitTextToSize(pdfText(p.t), widths[i] - 2 * PAD).length, 0);
      return Math.min(H - TOP - BOT - 80, (Math.max(1, ...t.head.map((h, i) => lines(t.rows[0][i], i))) + 1) * LH + 4 * PAD + 8);
    };
    B.forEach((b, at) => {
      if (b.k === 'cover') {
        doc.setFillColor(6, 36, 63); doc.rect(0, 0, W, H, 'F'); y = 300;
        text(b.title, { s: 30, b: 1, c: WHITE }); text(b.sub, { s: 30, c: WHITE }); y += 24; text(b.by, { s: 13, c: WHITE }); doc.addPage(); y = TOP; return;
      }
      if (b.k === 'toc') { text('Contents', ST.h2); y += 6; b.items.forEach((t, i) => { text((i + 1) + '.  ' + t, { s: 11, c: BODY }); y += 3; }); return; }
      if (b.k === 'table') {
        const widths = (b.w || b.head.map(() => 100 / b.head.length)).map((p) => CW * p / 100);
        room(startOf(b));
        doc.autoTable({ startY: y + 6, margin: { left: M, right: M, top: TOP, bottom: BOT }, head: [b.head.map(pdfText)], body: b.rows.map((r) => b.head.map((h, i) => cellFor(r[i], widths[i]))), theme: 'grid', tableWidth: CW, rowPageBreak: 'avoid',
          columnStyles: Object.fromEntries(widths.map((w, i) => [i, { cellWidth: w }])),
          styles: { font: 'helvetica', fontSize: SIZE, cellPadding: PAD, textColor: BODY, lineColor: LINE, lineWidth: 0.5, valign: 'top', overflow: 'linebreak' }, headStyles: { fillColor: BLUE, textColor: WHITE, fontStyle: 'bold' },
          willDrawCell: (d) => { if (d.cell.raw && d.cell.raw.marked) { d.cell.kept = d.cell.text; d.cell.text = []; } },
          didDrawCell: (d) => {
            const m = d.cell.raw && d.cell.raw.marked; if (!m || !d.cell.kept) return;
            d.cell.kept.forEach((l, i) => {
              const bold = m.bold.indexOf(l) >= 0, url = m.urls[l], x = d.cell.x + PAD, top = d.cell.y + PAD + i * LH;
              doc.setFont('helvetica', bold ? 'bold' : 'normal'); doc.setFontSize(SIZE); doc.setTextColor.apply(doc, url ? LINK : bold ? INK : BODY);
              doc.text(l, x, top, { baseline: 'top' }); if (url) doc.link(x, top, doc.getTextWidth(l), LH, { url });
            });
          } });
        y = doc.lastAutoTable.finalY + 10; return;
      }
      const p = ST[b.k] || ST.p;
      const next = B[at + 1], under = next && next.k === 'h3' ? B[at + 2] : next;
      y += p.gap || 0; room(b.k === 'li' && b.lead ? p.s * 1.38 * 3 : p.keep && under && under.k === 'table' ? startOf(under) + (under === next ? 34 : 58) : p.keep || p.s * 1.38);
      if (b.k !== 'li') { text(b.t, p, b.url); return; }
      doc.setFont('helvetica', 'normal'); doc.setFontSize(p.s); doc.setTextColor.apply(doc, p.c); doc.text('-', M, y, { baseline: 'top' });
      if (b.lead) text(b.lead, Object.assign({}, p, { b: 1, c: INK }));
      text(b.t, p, b.url);
      (b.links || []).forEach((l) => text(l.label, { s: 8.5, i: p.i }, l.url));
      (b.more || []).filter(Boolean).forEach((m) => text(m, Object.assign({}, p, { i: 22 })));
    });
    const pages = doc.internal.getNumberOfPages(), cover = B[0] && B[0].k === 'cover', title = pdfText(runningTitle(B));
    for (let i = cover ? 2 : 1; i <= pages; i += 1) {
      doc.setPage(i); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); doc.setTextColor.apply(doc, MUTED); doc.setDrawColor.apply(doc, LINE); doc.setLineWidth(0.5);
      if (i > 1) { doc.text(title, M, 30); if (!cover) doc.text(cap(ZP.doc), W - M, 30, { align: 'right' }); doc.line(M, 38, W - M, 38); }
      doc.line(M, H - 30, W - M, H - 30); doc.text('Exported ' + ZP.fmtDate(new Date().toISOString()), M, H - 18); doc.text('Page ' + i + ' of ' + pages, W - M, H - 18, { align: 'right' });
    }
    return doc.output('arraybuffer');
  }
  ZP.saveFile = async (filename, data, mime) => {
    const no = () => ZP.say('Could not save ' + filename + '. Saving files is not available in this view.', 'err');
    /* Inside Claude a file is saved only through Claude: a plain download link is refused there without a sign. */
    if (window.claude && window.claude.use) {
      ZP.say('Saving ' + filename + '...'); const d = await dl; if (!d) return no();
      try { await d.save({ filename, data }); ZP.say('Saved ' + filename + '.', 'ok'); } catch (e) { if (e && e.code === 'declined') ZP.say(''); else no(); }
      return;
    }
    try { const a = el('a'); a.href = URL.createObjectURL(new Blob([data], { type: mime })); a.download = filename; document.body.append(a); a.click(); a.remove(); ZP.say('Saved ' + filename + '.', 'ok'); } catch (e) { no(); }
  };
  /* One file name rule: the page title with a hyphen for every run of other characters. */
  ZP.fileName = () => String(O.title()).replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-+|-+$/g, '') || 'page';
  const exScreen = () => document.getElementById('z-ex');
  const exOpen = () => !!exScreen() && !exScreen().hidden;
  /* With the preview on screen the file holds what it shows; without it, what the page holds now. */
  ZP.exportAs = async (fmt) => {
    const name = ZP.fileName();
    try {
      if (exOpen()) { if (document.activeElement && exScreen().contains(document.activeElement)) document.activeElement.blur(); } else fresh();
      const B = output();
      if (fmt === 'md') return await ZP.saveFile(name + '.md', toMd(B), 'text/markdown');
      if (fmt === 'docx') return await ZP.saveFile(name + '.docx', toDocx(B).buffer, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document');
      if (!window.jspdf || !window.jspdf.jsPDF || !window.jspdf.jsPDF.API.autoTable) return ZP.say('The PDF library did not load. Reload the page and try again, or export as Word or Markdown.', 'err');
      return await ZP.saveFile(name + '.pdf', toPdf(B), 'application/pdf');
    } catch (e) { return ZP.say('The file could not be made. Reload the page and try again.', 'err'); }
  };

  /* The preview screen */
  function editable(tag, obj, key, cls) {
    const marked = () => (EX.changed.get(obj) || {})[key];
    const n = el(tag, 'z-ed' + (cls ? ' ' + cls : '') + (marked() ? ' changed' : ''), str(obj[key]));
    n.contentEditable = 'true'; n.spellcheck = false;
    n.onblur = () => {
      const v = n.textContent.replace(/\u00A0/g, ' ').trim(); if (v === str(obj[key]).trim()) return;
      if (!marked()) { EX.changed.set(obj, Object.assign({}, EX.changed.get(obj), { [key]: true })); EX.edits += 1; }
      obj[key] = v; n.classList.add('changed');
      /* The page is not drawn again here: a click that ends the edit must still reach its button. */
      exCount();
    };
    n.onkeydown = (e) => { if (e.key === 'Enter' || e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); n.blur(); } };
    return n;
  }
  const remover = (item) => { const x = el('button', 'z-rm', '\u00D7'); x.type = 'button'; x.title = 'Remove'; x.setAttribute('aria-label', 'Remove this line from the file'); x.onclick = () => { item.gone = true; EX.removed += 1; exDraw(); }; return x; };
  const outLink = (l) => { const a = link(l.label, l.url); a.className = 'z-exl'; return a; };
  /* Characters the PDF writer cannot print, after its own replacements. */
  const PDF_LOST = /[^\x09\x0A\x0D\x20-\x7E\u00A0-\u00FF\u2018\u2019\u2032\u201C\u201D\u2033\u2013\u2014\u2212\u2026\u2122\u2009\u202F\u2022\u2265\u2264\u2192\u2605]/;
  function exCount() {
    const n = document.getElementById('z-exn'); if (!n) return;
    const approved = ZP.lines().filter((x) => x.line.status === 'approved').length, analysis = EX.B.some((b) => b.k === 'cover');
    n.textContent = [analysis && approved ? approved + ' approved in green' : '', EX.edits ? EX.edits + ' edited' : '', EX.removed ? EX.removed + ' removed' : '', EX.fmt === 'pdf' && PDF_LOST.test(JSON.stringify(output())) ? 'Some characters show as ? in PDF. Use Word' : ''].filter(Boolean).join(' \u00B7 ') || 'Click text to edit, \u00D7 to remove';
  }
  function exSheet(sheet) {
    const B = output(); let ul = null;
    sheet.textContent = '';
    B.forEach((b) => {
      if (b.k !== 'li') ul = null;
      if (b.k === 'cover') { const c = el('div', 'z-cover'); c.append(editable('h1', b, 'title'), editable('p', b, 'sub', 'z-cs'), editable('p', b, 'by')); sheet.append(c); return; }
      if (b.k === 'toc') {
        const o = el('ol', 'z-toc');
        b.items.forEach((t, i) => { const li = el('li'), go = el('button', '', t); go.type = 'button'; go.onclick = () => { const h = sheet.querySelectorAll('h2.z-ed')[i]; if (h && h.scrollIntoView) h.scrollIntoView({ block: 'start' }); }; li.append(go); o.append(li); });
        sheet.append(el('h2', '', 'Contents'), o); return;
      }
      if (b.k === 'table') {
        const wrap = el('div', 'z-exw'), t = el('table'), h = el('tr');
        b.head.forEach((c, i) => { const th = el('th'); if (b.w) th.style.width = b.w[i] + '%'; th.append(editable('span', b.head, i)); h.append(th); }); t.append(h);
        b.rows.forEach((r) => {
          const tr = el('tr');
          b.head.forEach((x, i) => {
            const td = el('td');
            if (Array.isArray(r[i])) r[i].forEach((p) => { const d = el('div'); if (p.url) d.append(outLink({ label: p.t, url: p.url })); else if (str(p.t).trim()) d.append(editable(p.b ? 'b' : 'span', p, 't', p.add ? 'z-add' : '')); td.append(d); });
            else td.append(editable('span', r, i));
            if (i === b.head.length - 1) td.append(remover(r));
            tr.append(td);
          });
          t.append(tr);
        });
        wrap.append(t); sheet.append(wrap); return;
      }
      if (b.k === 'li') {
        if (!ul) { ul = el('ul'); sheet.append(ul); }
        const li = el('li');
        if (b.lead) li.append(editable('b', b, 'lead'), document.createTextNode(': '));
        li.append(editable('span', b, 't', b.add ? 'z-add' : b.url && safe(b.url) ? 'z-lk' : ''));
        (b.links || []).forEach((l) => li.append(' ', outLink(l)));
        li.append(remover(b));
        (b.more || []).forEach((m, i) => { if (!m) return; const d = el('div'); d.append(editable('span', b.more, i, 'z-add')); li.append(d); });
        ul.append(li); return;
      }
      const n = editable(b.k === 'q' ? 'blockquote' : b.k, b, 't', b.url && safe(b.url) ? 'z-lk' : '');
      if (b.k === 'q') { const d = el('div', 'z-exq'); d.append(n, remover(b)); sheet.append(d); return; }
      sheet.append(n);
    });
  }
  function exDraw() {
    const s = exScreen(), side = s.querySelector('.z-exa'), top = s.scrollTop;
    side.textContent = '';
    const seg = el('div', 'z-seg'); seg.id = 'z-exf';
    Object.keys(EXT).forEach((f) => { const b = el('button', '', EXT[f]); b.type = 'button'; b.dataset.v = f; b.setAttribute('aria-pressed', String(EX.fmt === f)); b.onclick = () => { EX.fmt = f; exDraw(); }; seg.append(b); });
    side.append(el('h3', '', 'File type'), seg, el('h3', '', 'Sections'));
    EX.B.filter((b) => b.k === 'h2').forEach((b) => {
      const l = el('label'), c = el('input'); c.type = 'checkbox'; c.checked = !EX.off[b.sec];
      c.onchange = () => { EX.off[b.sec] = !c.checked; exSheet(s.querySelector('.z-sheet')); };
      l.append(c, document.createTextNode(b.sec)); side.append(l);
    });
    const n = el('p'); n.id = 'z-exn'; side.append(n);
    s.querySelector('#z-exdl').textContent = 'Download ' + EXT[EX.fmt];
    exCount(); exSheet(s.querySelector('.z-sheet')); s.scrollTop = top;
  }
  function exClose() {
    const s = exScreen(); if (!s || s.hidden) return;
    s.hidden = true; document.body.style.overflow = '';
    const b = document.getElementById('b-export'); if (b) b.focus();
  }
  function exportOpen() {
    let s = exScreen();
    if (!s) {
      s = el('div', 'z-ex'); s.id = 'z-ex'; s.setAttribute('role', 'dialog'); s.setAttribute('aria-modal', 'true'); s.setAttribute('aria-label', 'Export preview');
      const h = el('div', 'z-exh'), m = el('p', 'z-msg'), body = el('div', 'z-exb'), go = btn('Download', 'pri', () => ZP.exportAs(EX.fmt));
      go.id = 'z-exdl'; m.id = 'z-exm'; m.setAttribute('role', 'status');
      h.append(btn('Back to the ' + ZP.doc, '', exClose), el('h2', '', 'Export this ' + ZP.doc), btn('Reset edits', '', () => { EX.source = null; EX.off = {}; fresh(); exDraw(); }), go, m);
      body.append(el('aside', 'z-exa'), el('div', 'z-sheet'));
      s.append(h, body); document.body.append(s);
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && exOpen()) exClose(); });
    }
    fresh(); s.hidden = false; document.body.style.overflow = 'hidden';
    s.querySelector('#z-exm').textContent = ''; exDraw(); s.scrollTop = 0; s.querySelector('.z-exh button').focus({ preventScroll: true });
  }
  ZP.dialogs = { refresh, history, exportOpen, publish };

  /* Start. The page is drawn at once. Claude hands over a capability later, sometimes much later, so nothing here
     waits on a timer: each feature is switched on when its promise resolves. */
  ZP.init = (opts) => {
    O = opts; D = ZP.data = opts.data; ZP.doc = DOC[D.kind] || 'page'; load(D);
    [['b-refresh', refresh], ['b-hist', history], ['b-export', exportOpen], ['b-publish', publish]].forEach((x) => { const b = document.getElementById(x[0]); if (b) b.onclick = x[1]; });
    const c = window.claude, use = (k) => (c && c.use ? Promise.resolve().then(() => c.use(k)).catch(() => null) : Promise.resolve(null));
    wait = !!(c && c.use); O.render(); soft();
    dl = use('downloads');
    use('mcp').then(async (m) => {
      mcp = m; wait = false; soft();
      if (!mcp) { ZP.say(MSG.not_added); return; }
      try {
        /* A lean page was built from a small copy of a stored version: it reads the whole one, and saves nothing. */
        if (D.lean) await show(null);
        else if (D.kind !== 'battle_card' && D.build_id) { D.version = await Z.save(D, D.change_summary); soft(); }
        await ZP.sync();
      } catch (e) { ZP.say(ZP.err(e), 'err'); }
      document.addEventListener('visibilitychange', () => { if (!document.hidden) ZP.sync().catch(() => {}); });
    });
  };
})();
/* SHARED:END js */
```



&nbsp;