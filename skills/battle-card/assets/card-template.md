Battle card HTML template. The file is inside the code fence below. Write it out unchanged with the command in SKILL.md, section "Get the files": python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" assets/card-template.md assets/card-template.html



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
/* SHARED:BEGIN v1 css */
/* Shared page parts: the one theme, header, hero, tab bar, deal tiles, section heading, review bar, row table and dialogs
   of the three pages. A template adds only the classes of its own content, and takes every colour from the --z-* variables. */
:root{color-scheme:light;--z-bg:#fff;--z-soft:#f9fafb;--z-line:#d1d5db;--z-ink:#161714;--z-body:#4b5563;--z-muted:#6b7280;--z-accent:#fe7f50;--z-win:#1f6b3a;--z-loss:#b91c1c;--z-rep:#2f7a78;--z-link:#1d4ed8;--z-part:#b45309}
*{box-sizing:border-box}
body{margin:0;background:var(--z-bg);color:var(--z-ink);font:14px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-wrap:anywhere}
.wrap{max-width:1280px;margin:0 auto;padding:0 32px}@media(max-width:700px){.wrap{padding:0 18px}}
main.wrap{min-width:0;padding-top:24px;padding-bottom:96px}
main h2{margin:0;font-size:16px;font-weight:700;line-height:1.4}main h3{margin:0;font-size:14px;font-weight:600;line-height:1.4}
main p{margin:0;color:var(--z-body)}main a{color:var(--z-link);text-decoration:underline;text-underline-offset:2px}
:focus-visible{outline:2px solid var(--z-accent);outline-offset:2px}
.z-dark{background:#161714;color:#fff;font-family:"Instrument Sans",Inter,system-ui,sans-serif}
.z-hero{padding-top:40px;padding-bottom:32px}
.z-eyebrow{display:flex;gap:12px;align-items:center;margin:0 0 16px;text-transform:uppercase;letter-spacing:.04em;font-size:13px;font-weight:600}.z-eyebrow::before{content:"";width:8px;height:8px;flex:none;background:var(--z-accent)}
.z-dark h1{margin:0;font-weight:400;font-size:clamp(30px,4vw,46px);line-height:1.1;letter-spacing:-.03em}.z-acc{color:var(--z-accent)}
.z-sub{margin:14px 0 0;max-width:90ch;font-size:15.5px;color:#c3c6bb}.z-sub:empty,.z-eyebrow:empty{display:none}
.z-state{display:inline-flex;align-items:center;height:22px;padding:0 9px;margin-left:12px;border:1px solid rgba(255,255,255,.3);border-radius:99px;font:600 11.5px Inter,sans-serif;letter-spacing:0;vertical-align:middle}.z-state.published{border-color:#4ade80;color:#4ade80}
.z-nav{position:sticky;top:0;z-index:5;border-top:1px solid rgba(255,255,255,.18)}
#z-nav{display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.25) transparent;padding-top:10px;padding-bottom:10px;color:#c3c6bb}
.z-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px;align-items:start;margin:0 0 16px}
.z-stat{border:1px solid var(--z-line);border-left:3px solid var(--z-accent);border-radius:10px;padding:14px 16px}.z-stat.won{border-left-color:var(--z-win)}.z-stat.lost{border-left-color:var(--z-loss)}
.z-stat .k{display:block;margin-bottom:6px;font-size:12px;color:var(--z-body)}.z-stat .z-num{height:auto;padding:0;border:0;border-radius:4px;background:none;font-size:18px;font-weight:700;line-height:1.3;color:var(--z-ink)}
.z-prog{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin:0 0 24px;padding:14px 20px;border:1px solid var(--z-line);border-radius:10px}.z-prog+.z-sh{margin-top:0}
.z-prog .bar{flex:1;min-width:160px;height:6px;border-radius:99px;overflow:hidden;background:var(--z-line)}.z-prog .bar i{display:block;height:100%;background:var(--z-win)}
.z-sh{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:24px 0 10px}.z-sh:first-child{margin-top:0}.z-sh .z-cnt{margin-left:auto}
.z-cnt{border:0;background:none;padding:0;font:inherit;font-size:12px;color:var(--z-muted);text-decoration:underline dotted;text-underline-offset:3px;cursor:pointer}.z-cnt[aria-pressed=true]{color:var(--z-ink);font-weight:600}
.z-note{margin:12px 0;font-size:13px;color:var(--z-muted)}
.z-head{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding-top:22px;padding-bottom:4px}
.z-logo svg{height:28px;width:auto;display:block}
.z-tools{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.z-btn{display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:30px;padding:0 12px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit;font-size:12.5px;font-weight:500;line-height:1;white-space:nowrap;cursor:pointer}
.z-btn:hover{background:var(--z-soft)}.z-btn.pri{background:var(--z-ink);border-color:var(--z-ink);color:var(--z-bg)}.z-btn.pri:hover{opacity:.88}
.z-btn.sm{min-height:26px;padding:0 10px;font-size:12px}.z-btn[disabled]{opacity:.5;cursor:not-allowed}
.z-head .z-btn{min-height:36px;padding:0 16px;font-size:14px;background:transparent;color:var(--z-head-ink,#fff);border-color:color-mix(in srgb,var(--z-head-ink,#fff) 22%,transparent)}
.z-head .z-btn:hover{background:color-mix(in srgb,var(--z-head-ink,#fff) 10%,transparent)}
.z-head .z-btn.pri{background:var(--z-head-ink,#fff);border-color:var(--z-head-ink,#fff);color:var(--z-head-bg,#161714)}
.z-tab{display:flex;gap:9px;align-items:center;flex:none;white-space:nowrap;text-decoration:none;padding:6px 12px;border-radius:6px;color:inherit;font-weight:500;font-size:14.5px;cursor:pointer}
.z-tab::before{content:"";width:8px;height:8px;flex:none;background:transparent}
.z-tab[aria-current=page]{background:var(--z-head-ink,#fff);color:var(--z-head-bg,#161714)}.z-tab[aria-current=page]::before{background:var(--z-accent)}
.z-tab .z-n{font-size:12px;opacity:.7}.z-tab .z-tag{height:18px;color:inherit;border-color:currentColor;opacity:.75}
.z-msg{margin:12px 0;font-size:13px;line-height:1.5;color:var(--z-body)}.z-msg:empty{display:none}.z-msg.ok{color:var(--z-win)}.z-msg.err{color:var(--z-loss)}
.z-banner{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:12px 0;padding:10px 14px;background:var(--z-soft);border:1px solid var(--z-line);border-radius:8px;font-size:13px;color:var(--z-ink)}
.z-blk{background:var(--z-bg);border:1px solid var(--z-line);border-radius:10px;overflow:hidden;margin:0 0 20px}
.z-grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) minmax(0,1fr) minmax(0,1.2fr)}
.z-hd{background:var(--z-soft);border-bottom:1px solid var(--z-line)}.z-hd .z-tag{padding:0 8px;margin-left:8px;vertical-align:middle;background:var(--z-bg)}.z-sub a{color:#fff;text-decoration:underline;text-underline-offset:2px}a.z-num{color:var(--z-link)}.z-qn{margin-left:2px}.z-hd span{padding:12px 20px;font-size:12px;font-weight:600;color:var(--z-ink)}.z-hd span+span{border-left:1px solid var(--z-line)}
.z-row{border-bottom:1px solid var(--z-line)}.z-row:last-child{border-bottom:0}
.z-c{min-width:0;padding:18px 20px;font-size:13px;line-height:20px;color:var(--z-body);overflow-wrap:anywhere}
.z-c1{grid-column:1}.z-c2{grid-column:2}.z-c3{grid-column:3}.z-c4{grid-column:4}
.z-c2,.z-c3,.z-c4{border-left:1px solid var(--z-line)}.z-nx{border-top:1px solid var(--z-line)}
.z-mr{display:flex;align-items:center;gap:6px;height:22px;white-space:nowrap;overflow:hidden}
.z-c>*{margin:0 0 8px}.z-c>:last-child{margin-bottom:0}.z-c p{margin:0}
.z-t{font-weight:600;color:var(--z-ink)}.z-fol{font-size:12px;color:var(--z-muted)}
.z-fb{display:grid;gap:6px}.z-c p+.z-fb{margin-top:8px}.z-fb button{display:flex;justify-content:space-between;align-items:center;gap:12px;width:100%;margin:0;padding:6px 10px;background:var(--z-soft);border:1px solid var(--z-line);border-left:3px solid color-mix(in srgb,var(--z-muted) 45%,var(--z-line));border-radius:8px;font:inherit;font-size:13px;line-height:20px;color:var(--z-muted);text-align:left;cursor:pointer}
.z-fb button:hover{background:var(--z-bg);border-color:var(--z-ink);color:var(--z-ink)}
.z-fb button[data-state=followed]{background:color-mix(in srgb,var(--z-win) 9%,var(--z-bg));border-color:color-mix(in srgb,var(--z-win) 35%,var(--z-bg));border-left-color:var(--z-win);color:var(--z-ink)}.z-fb button[data-state=followed] b{color:var(--z-win)}
.z-fb button[data-state=partly]{background:color-mix(in srgb,var(--z-part) 9%,var(--z-bg));border-color:color-mix(in srgb,var(--z-part) 35%,var(--z-bg));border-left-color:var(--z-part);color:var(--z-ink)}.z-fb button[data-state=partly] b{color:var(--z-part)}
.z-fb button[data-state=notFollowed]{background:color-mix(in srgb,var(--z-loss) 9%,var(--z-bg));border-color:color-mix(in srgb,var(--z-loss) 35%,var(--z-bg));border-left-color:var(--z-loss);color:var(--z-ink)}.z-fb button[data-state=notFollowed] b{color:var(--z-loss)}
.z-fb button[data-state]:hover{border-color:var(--z-ink)}
.z-fb b{flex:none;font-weight:600;color:var(--z-ink);white-space:nowrap;text-decoration:underline dotted;text-underline-offset:3px}
.z-links{display:flex;gap:4px 12px;flex-wrap:wrap;font-size:12px}.z-c a,.z-mbox a{color:var(--z-link);text-decoration:underline;text-underline-offset:2px}
.z-chip{display:inline-flex;align-items:center;flex:none;height:22px;padding:0 9px;border-radius:99px;font-size:11.5px;font-weight:600;line-height:1}
.z-chip.won{background:color-mix(in srgb,var(--z-win) 14%,var(--z-bg));color:var(--z-win)}.z-chip.lost{background:color-mix(in srgb,var(--z-loss) 10%,var(--z-bg));color:var(--z-loss)}
.z-chip.open{background:color-mix(in srgb,var(--z-accent) 16%,var(--z-bg));color:color-mix(in srgb,var(--z-accent) 62%,#000)}
.z-tag{display:inline-flex;align-items:center;flex:none;height:20px;padding:0 8px;border:1px solid var(--z-line);border-radius:4px;font-size:11px;font-weight:600;line-height:1;color:var(--z-muted);white-space:nowrap}
.z-tag.ok{color:var(--z-win);border-color:var(--z-win)}.z-tag.bad{color:var(--z-loss);border-color:var(--z-loss)}.z-tag.warn{color:color-mix(in srgb,var(--z-accent) 62%,#000);border-color:var(--z-accent)}
.z-lh{font-size:11px;font-weight:700;color:var(--z-muted)}.z-lh.won{color:var(--z-win)}.z-lh.lost{color:var(--z-loss)}.z-lh.open{color:color-mix(in srgb,var(--z-accent) 62%,#000)}
.z-na{color:var(--z-muted);font-size:13px}.z-c>.z-na{display:block}
.z-num{display:inline-flex;align-items:center;flex:none;height:22px;padding:0 9px;border:1px solid var(--z-line);border-radius:6px;background:none;font:inherit;font-size:12px;line-height:1;color:var(--z-body);text-decoration:underline dotted;text-underline-offset:3px;cursor:pointer}
span.z-num{text-decoration:none;cursor:default}.z-num[aria-expanded=true]{background:var(--z-soft);color:var(--z-ink)}
.z-list{list-style:none;padding:8px 10px;background:var(--z-soft);border-radius:6px;font-size:12.5px}.z-list li+li{margin-top:4px}.z-list small{color:var(--z-muted);font-size:12px;margin-left:6px}
.z-more{display:block;border:0;background:none;padding:0;margin-top:4px;font:inherit;font-size:12px;color:var(--z-ink);text-decoration:underline;cursor:pointer}
.z-q{margin:8px 0 0;padding:0 0 0 10px;border-left:2px solid var(--z-line)}.z-q p{color:var(--z-ink)}
.z-by{display:flex;gap:2px 8px;flex-wrap:wrap;align-items:center;margin-top:2px;font-size:12px;color:var(--z-muted)}.z-by a{color:var(--z-link)}
/* A suggestion is a small card: a colour border on the left, the action label, the text, the buttons. */
.z-ln{padding:8px 10px 9px 11px;background:var(--z-bg);border:1px solid var(--z-line);border-left:3px solid var(--z-accent);border-radius:8px}.z-ln.rep{border-left-color:var(--z-rep)}.z-ln.ok{border-left-color:var(--z-win)}.z-ln.rej{border-left-color:var(--z-muted)}
.z-la{display:block;margin:0 0 3px;font-size:10.5px;font-weight:700;line-height:16px;letter-spacing:.06em;text-transform:uppercase;color:color-mix(in srgb,var(--z-accent) 62%,#000)}.z-ln.rep .z-la{color:var(--z-rep)}.z-ln.rej .z-la{color:var(--z-muted)}.z-ln.rej .z-lt{color:var(--z-muted);text-decoration:line-through}.z-lt .z-tag{margin-left:8px;vertical-align:1px;text-decoration:none}
.z-rv{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:6px}
.z-ln textarea{display:block;width:100%;min-height:72px;box-sizing:border-box;padding:6px 8px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit}
.z-err{flex-basis:100%;font-size:12px;color:var(--z-loss)}
.z-modal{position:fixed;inset:0;z-index:30;display:flex;align-items:flex-start;justify-content:center;padding:10vh 16px;overflow-y:auto;background:rgba(22,23,20,.5)}.z-modal[hidden]{display:none}
.z-mbox{box-sizing:border-box;width:100%;max-width:520px;padding:24px;border-radius:8px;background:var(--z-bg);color:var(--z-ink);font-size:14px;line-height:1.5}.z-mbox.wide{max-width:820px}
.z-mbox h3{margin:0 0 8px;font-size:18px;font-weight:600}.z-mbox p{margin:0 0 8px;color:var(--z-body)}.z-mbox .z-acts{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:20px}.z-mbox .z-btn{min-height:34px;padding:0 14px;font-size:13.5px}.z-mbox .z-btn.sm{min-height:28px;padding:0 10px;font-size:12.5px}
.z-mbox pre{margin:12px 0 0;padding:10px;white-space:pre-wrap;background:var(--z-soft);border:1px solid var(--z-line);border-radius:6px;font:13px/1.5 ui-monospace,Menlo,monospace}
.z-vrow{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--z-line)}.z-vrow:first-child{border-top:1px solid var(--z-line)}
.z-vrow small{display:block;font-size:12.5px;color:var(--z-muted)}.z-vrow .z-rv{margin:0;justify-content:flex-end}
/* The evidence panel: the one dialog, drawn as a full-height drawer on the right. */
.z-modal.dw{padding:0;justify-content:flex-end;align-items:stretch;overflow:hidden}
.z-mbox.dw{display:flex;flex-direction:column;width:480px;max-width:100%;height:100%;padding:0;border-radius:0;overflow:hidden}
.z-dh{display:flex;gap:12px;align-items:flex-start;justify-content:space-between;padding:20px 24px 14px;border-bottom:1px solid var(--z-line)}.z-dh>div{min-width:0}.z-dh h3{margin:0 0 8px}
.z-x{flex:none;width:32px;height:32px;padding:0;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit;font-size:20px;line-height:1;cursor:pointer}.z-x:hover{background:var(--z-soft)}
.z-db{flex:1;min-height:0;overflow-y:auto;padding:16px 24px 32px;font-size:13px}.z-db h4{margin:0 0 8px;font-size:15px;font-weight:600;line-height:1.4}.z-db h4 small{margin-left:8px;font-size:12px;font-weight:500;color:var(--z-muted)}
.z-db .z-lh{display:block;margin:18px 0 6px}.z-db .z-list{margin:0;padding:10px 12px}.z-db .z-list li{display:flex;flex-wrap:wrap;gap:0 8px;align-items:baseline}.z-db .z-list small{margin-left:0}
.z-fi{display:block;width:100%;min-height:34px;margin:0 0 10px;padding:0 10px;border:1px solid var(--z-line);border-radius:6px;background:var(--z-bg);color:var(--z-ink);font:inherit;font-size:13px}.z-db .z-more{margin-top:10px}.z-db .z-q{margin:0 0 14px}.z-db .z-note{margin:0 0 8px}
.z-seg{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 18px}
.z-seg button{min-height:28px;padding:0 10px;border:1px solid var(--z-line);border-radius:99px;background:var(--z-bg);color:var(--z-body);font:inherit;font-size:12px;font-weight:500;line-height:1;white-space:nowrap;cursor:pointer}
.z-seg button:hover{background:var(--z-soft);color:var(--z-ink)}.z-seg button[aria-pressed=true]{background:var(--z-ink);border-color:var(--z-ink);color:var(--z-bg)}
.z-rp{margin:8px 0 0 12px;padding:8px 10px;background:var(--z-soft);border-radius:6px}.z-rp .z-lh{margin:0 0 2px}.z-rp p{margin:0;color:var(--z-ink)}
@media(max-width:600px){.z-mbox.dw{width:100%}}
.z-df{margin-top:12px;padding:10px 12px;max-height:40vh;overflow:auto;background:var(--z-soft);border:1px solid var(--z-line);border-radius:6px;font-size:13px}.z-df ul{margin:4px 0 8px;padding-left:18px}.z-ch{margin:0 0 8px}.z-ch b{display:block}.z-ch p{margin:2px 0 0;white-space:pre-wrap;overflow-wrap:anywhere;color:var(--z-ink)}.z-ch .z-lh{display:inline-block;min-width:48px;margin-right:6px}
@media(max-width:860px){.z-grid{display:block}.z-hd span+span{display:none}.z-row{border-bottom:6px solid var(--z-soft)}.z-c{border-left:0;border-top:0;border-bottom:1px solid var(--z-line)}.z-c:last-child{border-bottom:0}
.z-c[data-l]:not(:empty)::before{content:attr(data-l);display:block;margin-bottom:6px;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--z-muted)}
.z-mr{height:auto;min-height:22px;flex-wrap:wrap;white-space:normal}.z-vrow{grid-template-columns:auto minmax(0,1fr)}.z-vrow .z-rv{grid-column:1/3;justify-content:flex-start}}
@media(max-width:480px){.z-tools{display:grid;grid-template-columns:1fr 1fr;width:100%}}
@media print{.z-head,.z-nav,.z-prog,.z-modal,.z-rv,.z-msg,.z-banner,.z-more,.z-sh .z-btn{display:none!important}.z-dark{background:#fff;color:#161714}.z-hero{padding-top:0}.z-sub{color:#4b5563}.z-state{border-color:#6b7280}.z-row{break-inside:avoid}}
/* The export preview: a full screen over the page with its choices on the left and the document on the right. */
.z-ex{position:fixed;inset:0;z-index:25;overflow:auto;background:var(--z-soft)}.z-ex[hidden]{display:none}
.z-exh{position:sticky;top:0;z-index:2;display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:10px 20px;background:var(--z-bg);border-bottom:1px solid var(--z-line)}.z-exh h2{margin:0 auto 0 6px;font-size:16px}.z-exh .z-msg{margin:0;font-size:12px}
.z-exb{display:grid;grid-template-columns:270px minmax(0,1fr);gap:20px;max-width:1240px;margin:0 auto;padding:20px}
.z-exa{align-self:start;position:sticky;top:72px;max-height:calc(100vh - 92px);overflow:auto;padding:16px;background:var(--z-bg);border:1px solid var(--z-line);border-radius:10px;font-size:13px}
.z-exa h3{margin:18px 0 8px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--z-muted)}.z-exa h3:first-child{margin-top:0}.z-exa p{margin:6px 0;color:var(--z-muted);font-size:12px}.z-exa .z-seg{margin:0}.z-exa label{display:flex;gap:8px;align-items:flex-start;margin:5px 0}
.z-sheet{min-width:0;padding:32px 56px 56px;background:var(--z-bg);border:1px solid var(--z-line);border-radius:4px;box-shadow:0 2px 14px rgba(0,0,0,.08)}
.z-sheet h1{margin:0 0 8px;font-size:26px;line-height:1.2}.z-sheet h2{margin:36px 0 12px;font-size:21px;color:#0a7cc4;scroll-margin-top:80px}.z-sheet h3{margin:20px 0 6px;font-size:15px}
.z-sheet p{margin:6px 0;color:var(--z-body);white-space:pre-wrap}.z-sheet ul{margin:6px 0;padding-left:20px;color:var(--z-body)}.z-sheet li{margin:6px 0;white-space:pre-wrap}.z-sheet li b{color:var(--z-ink)}.z-sheet blockquote{display:inline-block;margin:4px 0;padding-left:12px;border-left:3px solid var(--z-line);color:var(--z-muted);font-style:italic}
.z-sheet a,.z-sheet .z-exl{margin-right:6px;color:var(--z-link);text-decoration:underline}
.z-exw{overflow-x:auto}.z-sheet table{width:100%;border-collapse:collapse;margin:8px 0;font-size:12.5px}.z-sheet th{padding:7px 10px;background:#0a7cc4;border:1px solid #0a7cc4;color:#fff;text-align:left}.z-sheet td{padding:8px 10px;border:1px solid var(--z-line);vertical-align:top;color:var(--z-body);white-space:pre-wrap}.z-sheet td b{color:var(--z-ink);display:block}
.z-cover{margin:-32px -56px 28px;padding:90px 56px 80px;background:linear-gradient(135deg,#06243f,#0a7cc4 70%,#5aa832)}.z-sheet .z-cover h1,.z-sheet .z-cover p{margin:0;color:#fff;font-size:38px;font-weight:400;line-height:1.2}.z-sheet .z-cover p:last-child{margin-top:26px;font-size:16px}
.z-toc{columns:2;padding-left:20px}.z-toc button{padding:0;border:0;background:none;font:inherit;color:var(--z-link);cursor:pointer;text-align:left}
.z-sheet .z-lk{color:var(--z-link);text-decoration:underline}.z-ed{border-radius:3px;outline:none}.z-ed:hover{background:rgba(254,127,80,.1)}.z-ed:focus{box-shadow:0 0 0 2px var(--z-accent)}.z-ed.changed{background:#fff3bf;color:var(--z-ink)}.z-sheet .z-add{background:#e8f7df;color:var(--z-ink)}.z-sheet .z-add.changed{background:#fff3bf}
.z-rm{border:0;background:none;padding:0 6px;color:var(--z-muted);font-size:16px;line-height:1;cursor:pointer;opacity:0}li:hover>.z-rm,tr:hover .z-rm,.z-exq:hover>.z-rm,.z-rm:focus-visible{opacity:1}@media(hover:none){.z-rm{opacity:1}}
@media(max-width:860px){.z-exb{display:block;padding:12px}.z-exa{position:static;max-height:none;margin-bottom:12px}.z-sheet{padding:20px 16px 32px}.z-cover{margin:-20px -16px 20px;padding:48px 16px}.z-toc{columns:1}}
div.z-hd>span:only-child{display:block}
/* Side panel, after the app's battle card drawer. */
.z-modal.dw{background:rgba(15,23,42,.32)}
.z-mbox.dw{width:520px;border-left:1px solid #e2e8f0;box-shadow:-8px 0 24px rgba(15,23,42,.08);background:#fff;color:#333;font:13px/1.5 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;text-align:left;animation:zp-in .2s ease-out}
@keyframes zp-in{from{transform:translateX(24px);opacity:0}to{transform:none;opacity:1}}
@media(prefers-reduced-motion:reduce){.z-mbox.dw{animation:none}}
@media(max-width:640px){.z-mbox.dw{width:100%}}
.zp-hd{display:flex;flex-direction:column;gap:10px;padding:20px 20px 14px;border-bottom:1px solid #e5e7eb}
.zp-bar{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:32px}
.z-mbox .zp-title{margin:0;font-size:16px;line-height:22px;font-weight:600;color:#333}
.z-mbox .zp-count{margin:-4px 0 0;font-size:13px;color:#6b7280}
.zp-close{height:32px;padding:0 10px;margin-right:-10px;border:0;border-radius:8px;background:none;color:#333;font:500 13px/1 inherit;font-family:inherit;cursor:pointer}.zp-close:hover{background:#f3f4f6}
.zp-seg{display:flex;flex-wrap:wrap;gap:6px}
.zp-seg button{height:28px;padding:0 12px;border:1px solid #d1d5db;border-radius:99px;background:#fff;color:#333;font:inherit;font-size:13px;line-height:1;white-space:nowrap;cursor:pointer}
.zp-seg button:hover{background:#f3f4f6}.zp-seg button[aria-pressed=true]{background:#397978;border-color:#397978;color:#fff}
.zp-find{display:block;width:100%;height:34px;padding:0 10px;border:1px solid #d1d5db;border-radius:8px;background:#fff;color:#333;font:inherit}
.zp-body{flex:1;min-height:0;overflow-y:auto;padding:16px 20px;background:#fff}
.zp-cards{display:flex;flex-direction:column;gap:12px}
.zp-card{padding:16px;border:1px solid #e5e7eb;border-radius:10px;box-shadow:0 1px 2px rgba(0,0,0,.05);display:flex;flex-direction:column;gap:8px}
.zp-top{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
.z-mbox a.zp-name,.zp-name{font-size:14px;font-weight:600;color:#397978;text-decoration:none}.z-mbox a.zp-name:hover{text-decoration:underline}span.zp-name{color:#333}
.z-mbox .zp-meta{margin:-6px 0 0;color:#6b7280}
.z-mbox .zp-none,.z-mbox .zp-note{margin:0;color:#6b7280}
.z-mbox .zp-empty{margin:0;padding:28px 16px;border:1px dashed #d1d5db;border-radius:10px;text-align:center;color:#6b7280}
.zp-h4{margin:0;font-size:14px;font-weight:600}
.zp-list{display:flex;flex-direction:column}
.zp-m{display:flex;flex-direction:column;gap:8px;padding:10px 0;border-top:1px solid #f3f4f6}.zp-m:first-child{padding-top:2px;border-top:0}.zp-m:last-child{padding-bottom:0}
.zp-m blockquote{margin:0;padding-left:10px;border-left:3px solid #d1d5db;color:#333;font-size:13px;line-height:20px}
.zp-by{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:4px 12px;font-size:12px;color:#6b7280}
.z-mbox a.zp-play{margin-left:auto;color:#4b5563;font-weight:500;text-decoration:none}.z-mbox a.zp-play:hover{text-decoration:underline}
.zp-rep{display:flex;flex-direction:column;gap:6px;color:#4b5563}.z-mbox .zp-rep p{margin:0;line-height:20px}.zp-rep b{color:#333;font-weight:600}.zp-rep .zp-by{justify-content:flex-start}
.zp-badge{display:inline-flex;align-items:center;flex:none;height:20px;padding:0 8px;border:1px solid #e5e7eb;border-radius:99px;background:#f9fafb;color:#4b5563;font-size:11px;font-weight:700;line-height:1;white-space:nowrap}
.zp-badge.won{color:#15803d;background:#dcfce7;border-color:#bbf7d0}.zp-badge.loss{color:#b91c1c;background:#fef2f2;border-color:#fecaca}.zp-badge.warn{color:#a16207;background:#fef9c3;border-color:#fde68a}
.zp-more{align-self:flex-start;border:0;background:none;padding:6px 0 0;color:#397978;font:inherit;font-weight:500;cursor:pointer}
.zp-ft{padding:12px 20px;border-top:1px solid #e5e7eb}.zp-ft[hidden]{display:none}
.z-mbox a.zp-go{display:flex;align-items:center;justify-content:center;min-height:44px;padding:0 16px;border-radius:8px;background:#397978;color:#fff;font-size:14px;font-weight:600;text-align:center;text-decoration:none}.z-mbox a.zp-go:hover{background:#2f6665}
/* A table never breaks a word to fit, and a count or a chip stays on one line. */
table{overflow-wrap:break-word}.z-num,.z-chip{white-space:nowrap}.z-c1 p{white-space:pre-line}
/* SHARED:END css */
</style>
</head>
<body>
<!-- SHARED:BEGIN v1 header -->
<div class="z-dark">
<header class="wrap z-head"><span class="z-logo" aria-label="Zime"><svg xmlns="http://www.w3.org/2000/svg" viewBox="-0.4 2.1 4176.4 1390.3" width="418" height="139"><path d="M592 114l-64 8-59 13-48 15-42 17-32 16-45 26-59 41-53 47-41 44-39 52-24 39-36 72-20 55-10 33-9 40-10 73 0 94 9 65 13 58 21 63 26 58 14 25 21 35 42 58 40 44 40 36 49 37 44 28 72 36 55 20 39 11 38 8 69 10 93 0 74-10 51-12 65-22 58-26 59-35 56-41 44-40 38-43 38-50 31-51 31-63 20-56 16-60 10-65 1-40-1-82-6-52-7-33-19-67-11-31-15-33-18-35-21-35-27-40-85 0-365 366 2 18-4 21-4 9-15 17-10 9-19 6-13 2-23-5-8-3-8-6-18-19-6-21-1-15 3-16 4-11 13-15 13-11 23-7 25 1 366-365 0-85-52-35-42-23-43-20-60-21-51-13-56-10-40-3zM684 242l47 6 51 11 37 12 19 8 56 28 14 13 5 15-5 16-11 12-13 5-10 0-58-28-37-14-43-12-45-7-51-1-50 1-43 7-46 12-44 17-37 18-49 32-31 26-27 26-32 39-31 48-21 40-12 31-10 33-5 23-8 51 0 81 7 52 17 60 23 52 15 28 18 27 15 21 23 26 22 22 38 32 24 17 46 26 30 13 43 16 47 10 40 5 87-1 46-7 41-11 33-12 39-18 32-19 37-26 30-25 19-19 22-26 27-36 15-26 21-40 20-55 7-31 5-25 4-40-1-62-3-33-6-33-15-52-18-42-17-32-4-15 6-17 10-10 6-3 9-3 6 1 12 4 7 6 7 11 27 51 16 46 15 64 7 55 2 46-5 53-8 48-7 30-20 58-30 57-18 30-44 55-33 34-29 25-43 32-76 40-21 8-52 15-37 9-61 6-42 2-52-5-48-8-29-7-57-20-58-30-30-18-55-44-34-33-25-29-32-43-40-76-8-21-15-52-9-39-6-56-2-43 5-53 8-48 7-30 12-37 9-20 29-58 18-30 45-56 36-37 24-20 32-24 32-20 56-29 33-12 50-14 53-9 55-5zM665 465l25 3 33 7 18 10 8 10 4 14-4 14-8 10-11 6-12 2-25-7-27-4-54 0-29 6-27 9-20 9-20 12-32 26-28 32-14 22-8 17-9 24-7 37-1 32 2 32 7 30 12 31 15 25 16 22 26 27 22 16 27 15 31 12 31 7 33 2 36-2 30-6 41-18 34-22 17-16 17-19 12-15 12-19 9-19 8-22 7-33 1-26-1-37-5-25-5-16-1-7 3-13 7-11 11-7 14-3 13 5 12 13 6 12 7 36 4 31 1 27-8 52-4 19-12 33-17 33-7 11-29 36-13 13-15 14-25 19-30 16-34 16-25 7-30 5-28 3-21 1-52-7-21-5-31-12-34-16-12-8-36-29-13-13-14-15-18-25-21-36-12-28-6-23-6-29-3-29-1-23 8-54 4-19 12-33 12-24 12-20 20-26 23-25 39-31 37-20 27-12 33-9 29-4 29-2z" fill="#ff8255"/><path d="M1151 81l-78 79 1 158 158 1 158-157-158-2-2-158z" fill="#4a9694"/><path d="M2164 257l1 147 88 1 91-1 1-73-1-74-93-1zM2804 490l-30 3-26 6-25 9-27 13-16 12-22 17-22 23-17 21-3 1-2-8-1-79-169 1-1 540 2 118 49 1 129-1 1-41 1-353 1-20 4-21 7-21 12-25 11-14 14-13 15-10 19-8 24-7 18-1 22 1 20 4 15 6 13 9 11 11 9 12 9 22 4 13 2 22 1 29 1 404 6 1 45 1 130-1 1-52 2-342 1-24 3-21 8-24 8-17 13-19 12-11 15-10 19-9 21-4 21-2 22 2 19 4 15 6 15 9 12 12 11 15 6 14 6 21 3 24 1 35 0 343 1 49 16 2 88 0 66-1 12-1 0-390-2-89-7-39-12-36-15-31-19-24-19-18-13-10-28-15-21-9-30-8-35-5-36-2-32 1-25 4-21 5-21 9-23 11-22 16-21 17-18 18-22 26-19-30-14-18-22-20-23-14-29-12-33-8-37-5zM3842 490l-41 3-33 6-35 10-32 14-26 14-33 23-29 26-23 25-28 42-18 36-12 31-9 38-5 34-3 39 1 39 5 40 4 24 9 34 11 28 18 35 18 27 22 27 26 25 25 18 27 17 31 15 30 10 31 7 34 5 37 2 38-1 51-6 49-13 42-19 40-25 30-29 15-18 15-23 25-48 11-28 2-10-22-1-135 0-12 22-16 18-21 18-24 13-22 8-25 5-40 1-26-2-28-8-25-11-21-15-16-17-12-21-10-27-7-34-3-23 1-8 55-1 421-1 2-13-1-57-11-69-10-34-10-27-17-34-15-24-19-25-29-31-21-17-27-18-32-16-19-8-28-8-26-5-39-4zM3872 628l23 4 22 8 18 11 15 14 15 22 12 25 12 38 3 11-1 5-186 1-107-2 0-9 4-21 9-28 16-27 22-22 26-16 26-10 35-5zM1808 508l-278 1-1 68 1 66 317 3-343 384 1 137 173 1 433-1 1-34-1-101-366-2 343-386 0-118-2-19zM2165 509l-1 435 1 223 178 0 2-17 0-96-1-545-81-1z" fill="#fff"/></svg></span>
<div class="z-tools"><button class="z-btn" id="b-refresh" type="button">Refresh</button><button class="z-btn" id="b-hist" type="button">Version history</button><button class="z-btn" id="b-export" type="button">Export</button><button class="z-btn pri" id="b-publish" type="button">Publish</button></div></header>
<div class="z-hero wrap"><p class="z-eyebrow" id="z-eb"></p><h1 id="z-h1"></h1><p class="z-sub" id="z-sub"></p></div></div>
<nav class="z-dark z-nav" aria-label="Sections"><div class="wrap" id="z-nav"></div></nav>
<main class="wrap"><div id="view"></div></main>
<!-- SHARED:END header -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>
<script>
// The next line holds the "data" object of the artifact_get answer. The build script puts it in.
const EMB = __CARD__;
/* SHARED:BEGIN v1 js */
/* Shared page code for the battle card, playbook and learning path pages.
   Edit only in skill-shared/shared-parts.html, then run sync.py. Three names are global: TOOLS, Z, ZP.

   Z  the Zime tools. Every tool name and every argument or answer field name of the server is in Z and nowhere else.
     Z.get({versionId, outline, lines})  the page data of one version (the newest one when versionId is left out).
                                      lines: true reads the learning lines with their decisions and no quotes
     Z.versions()                     [{id, number, state, by, at, summary}], newest first
     Z.diff({versionId, baseId})      {added[], removed[], changed[{rowId, what, before, after}], unchanged}: the whole
                                      text of each change, never cut
     Z.review({ids, decision, text})  decision: approved | rejected | pending; text alone is an edit; {all: true, decision}
                                      decides every pending line. Answers [{id, status, by, at, text}]
     Z.restore({versionId})           makes a new version from an old one
     Z.publish({confirm})             preview {counts, where, replaces}; with confirm {url}
     Z.newData()                      {since, calls, callItems, reason, dealsChanged, dealsNew, document, upToDate}; calls,
                                      dealsChanged and document are null when Zime cannot check them
     Z.save(data, summary)            stores a chat-built page as a version. Safe to repeat for one build_id. {id, number, state}
     Z.build({confirm})               battle card only: the same card again, from the page's own range, deal pick, product
                                      and document. no confirm {credits, deals, calls}; with confirm {versionId}
     Z.status({versionId})            {done, failed}
     Every call throws {case, message}. case: not_added | declined | approval | signed_out | no_right | blocked |
     no_answer | too_large | nothing_approved | refused | other.
     Each tool refuses arguments it does not know. Z.call cuts every call to the list in ARGS.

   ZP  the page parts.
     ZP.init({data, render, blocks, title, subject})  call once. Draws the page with render() at once, wires the four
                                      header buttons, and switches the Zime features on when Claude hands over the
                                      connector: then it saves the build once and reads the decisions. blocks() returns
                                      the export list, title() the page title (the export file name is made from it).
                                      subject {name, id, type, stage} is only needed when it is not data.subject.
     ZP.data  ZP.tab  ZP.doc          the data on screen, the open tab key, "battle card" | "playbook" | "learning path"
     ZP.head({eyebrow, title, accent, sub, noVersion})  the hero: eyebrow, heading with the state pill, and the sub line made
                                      of the version number (not with noVersion) and the sub parts. A sub part "\n" starts a
                                      new line. render() calls it.
     ZP.tabs([{key, label, n, tag}], show)   hash tabs. show(key) draws the tab. The tab stays in the link.
     ZP.tiles()                       the deal count tiles: Deals, Won and Lost (TILES names them; TILE_WORD puts "deals" after
                                      the number). A tile's number opens its deals in the side panel
     ZP.dealCount(n, word, title, ids)  a count that opens ZP.dealsPanel(title, ids). No deal list is drawn inside the page
     ZP.dealsPanel(title, ids)        the side panel with a deal list: name (a link to Pipeline review), outcome, stage and
                                      close date. 100 deals at a time with "Show more", and a name filter above 20 deals
     ZP.actionLabel(line)             what approving the line does: "Add to battle card", "Ask reps to do this better"...
                                      (ACT maps line.action). '' on a learning path, which has no review
     ZP.sectionHead(title, rows, tag) a section heading. With rows: "x of y reviewed" (a click shows only the rows that
                                      need review) and "Approve all". A learning path has no review, so no count
     ZP.reviewBar(rows)               "x of y suggestions reviewed", "Needs review (n)", "Approve all". '' when the
                                      page has no review. ZP.tabs puts it at the top of every tab that did not place it
     ZP.keep(row)  ZP.needsNote()     true when the row passes the needs review filter; the banner shown while it is on
     ZP.cols(rows)                    the four column headings
     ZP.rowGrid(rows, cols)           one table block: heading line plus ZP.row(row, cols) per row
     ZP.row(row, cols)                one four-column row with a line per side (won, lost, open). The side's chip is
                                      drawn once, in column 2 beside the deal count. Columns 2 and 3 show the side's
                                      summary; the quotes are in the evidence panel
     ZP.chip(side)  ZP.na()           the Won, Lost, Open chip and the one empty cell
     ZP.panel(row, side, state)       the evidence panel, a drawer on the right: the row title, the side's chip, the deals
                                      (each a link to its Pipeline review page) and every quote with the rep reply under
                                      it. state: all | followed | partly | notFollowed. The three "followed" bars and the
                                      deal count beside the chip open it
     ZP.cut(text, n)                  the text cut to about n characters at a word boundary, with "..."
     ZP.quote(q, withChip)            one quote with speaker, deal link, date and call link
     ZP.replyOf(q)                    the rep reply of a quote as a quote of its own: "Rep" when the reply names no
                                      speaker, and no time when the reply has none (never the customer's)
     ZP.num(n, word, list)            a clickable count. list: [{t, url, sub}] or a function giving it (opens under the
                                      count, in the same cell), "#tab" (jumps there) or an https link (opens it)
     ZP.dealItems(ids, bare)          the list for ZP.num from deal ids. bare: without the outcome word
     ZP.review(line)                  one learning line with Approve, Reject, Edit, Undo (learning path: Edit only). An
                                      edited line carries a grey "Edited" tag (line.edited), never who or when
     ZP.learning(cell, lines, label)  row-level lines into a cell: a line with a side gets that side's label, the rest
                                      go under label when one is given (the row grid gives none: the card's own
                                      action label says what the line is)
     ZP.reviewAll(lines, decision)    one call for many lines, for "Approve all"
     ZP.lines(sections)               every learning line as {line, row, side}
     ZP.shown(row)                    false for a playbook or learning path row that only repeats an earlier one
     ZP.reader(text)                  a note for the Sources tab without build talk; '' when nothing is left
     ZP.dealList(items)               the deal list component, from ZP.dealItems
     ZP.why()                         why review and the Zime buttons are off, or ''
     ZP.link(text, url)  ZP.btn(text, cls, fn)  ZP.plural(n, word)  ZP.safe(url)  ZP.cap(text)  ZP.SIDES  ZP.SRC
     ZP.list(words)                   "a, b and c"
     ZP.sideLabel(side)               "Learning from wins" | "Learning from losses" | "Learning from open deals"
     ZP.modal(build, wide)  ZP.closeModal()       the one dialog. wide: true for the wide box, 'dw' for the drawer
     ZP.redraw()                      draw the open tab again
     ZP.reload()                      read ZP.data again after it was changed in place (deals, links), then draw the page
     ZP.dialogs                       {refresh, history, exportOpen, publish}
     ZP.err(e)  ZP.say(text, kind)    the message for a failed call; the status line (kind: ok | err)
     ZP.coverBlocks, ZP.section, ZP.docRows, ZP.approved, ZP.sayable, ZP.clean, ZP.webLinks
                                      the parts of the exported document that blocks() is built from
     ZP.exportAs(fmt)                 pdf | docx | md, made from blocks(), or from the export preview while it is open
     The Export button opens a preview of blocks(): file type, sections, edits and removals, then the download
     ZP.saveFile(name, data, mime)    save through Claude, or a plain download when the page is a local file
     ZP.sync()                        read the decisions from Zime again; redraws only what changed
     ZP.fmtDate(d)  ZP.ts(sec)  ZP.el(tag, cls, text)  ZP.clamp(text)

   Review decisions (status, by, at) live in Zime only. The page data does not carry them: they are read after load. */
const TOOLS = { get: 'artifact_get', versions: 'artifact_versions', diff: 'artifact_diff', review: 'artifact_review',
  restore: 'artifact_restore', publish: 'artifact_publish', newData: 'artifact_new_data', save: 'artifact_save',
  build: 'artifact_build', status: 'artifact_status' };
const Z = {}, ZP = {};
(() => {
  const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined && x !== null) e.textContent = x; return e; };
  const DOC = { battle_card: 'battle card', playbook: 'playbook', learning_path: 'learning path' };
  const SIDES = ['won', 'lost', 'open'];
  const SIDE = { won: ['Won', 'Learning from wins'], lost: ['Lost', 'Learning from losses'], open: ['Open', 'Learning from open deals'] };
  /* A row from calls carries no source tag: the column heading says it. */
  const SRC = { doc: 'Your document', calls: '', web: 'Public web' };
  const STATE = { published: 'Published', draft: 'Draft', generating: 'Building', archived: 'Archived' };
  const MSG = {
    not_added: 'Zime is not connected in your Claude. Nothing was saved. 1. Open Claude Settings, Connectors and add Zime. 2. If Zime is not listed, open Zime, Agents, MCP. 3. Reload this page.',
    signed_out: 'You are signed out of Zime. Nothing was saved. 1. Open Claude Settings, Connectors. 2. Reconnect Zime. 3. Try again.',
    declined: 'Zime is switched off for this page in your Claude. Nothing was saved. Allow Zime when Claude asks, or turn it on for this page, then reload.',
    approval: 'Claude needs your approval to use Zime here. Nothing was saved. Press the button again and choose Allow when Claude asks.',
    no_right: 'Your Zime account cannot do this. Nothing was saved. Ask your company admin.',
    blocked: 'This Zime action is not available to you in Claude. Nothing was saved.',
    no_answer: 'Zime did not answer. Try again in a minute.',
    timeout: 'Zime took too long to answer. Try again in a minute.',
    too_large: 'This is too large to show here. Open it in your Claude chat.',
    nothing_approved: 'No suggestion is approved. Approve the ones you want, then publish.',
  };
  const ADMIN = 'Only a company admin can publish. Nothing was published. Ask your admin.';
  let O = {}, D = null, mcp = null, dl = null, deals = {}, built = {}, viewing = null, wait = false, needs = false, live = [], H = {};
  const safe = (u) => /^https:\/\//.test(u || '');
  const plural = (n, w) => n + (w ? ' ' + w + (n === 1 ? '' : 's') : '');
  const list = (a) => (a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);
  /* A summary made from a quote: about n characters, cut at a word boundary. */
  const cut = (text, n) => {
    const t = String(text || '').replace(/\s+/g, ' ').trim(); if (t.length <= n) return t;
    const s = t.slice(0, n + 1), i = s.lastIndexOf(' ');
    return (i > n * 0.6 ? s.slice(0, i) : s.slice(0, n)).replace(/[\s.,;:!?-]+$/, '') + '...';
  };
  const day = (d) => String(d || '').slice(0, 10);
  const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  /* Document tags and wording (check tags, "New", "Add to your ...") are used only when the page was checked against one. */
  const hasDoc = () => /^(document|redline|upload)$/.test(D.mode || '') || (D.sections || []).some((s) => (s.rows || []).some((r) => r.source === 'doc'));
  /* A playbook or learning path row that repeats an earlier one (same title, no new deal, quote or suggestion) is not
     drawn. Its suggestions stay tied to the lines of the row that is drawn (line.also), so one decision covers both. */
  let twins = new Set();
  const same = (t) => String(t || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  const findTwins = () => {
    twins = new Set(); if (D.kind === 'battle_card') return;
    const first = new Map();
    const lines = (r) => SIDES.flatMap((k) => ((r[k] && r[k].learning) || []).map((g) => [k + ' ' + same(g.text), g])).concat((r.learning || []).map((g) => ['row ' + same(g.text), g]));
    const facts = (r) => SIDES.flatMap((k) => (r[k] ? (r[k].dealIds || []).map((i) => k + ' d ' + i).concat((r[k].quotes || []).map((q) => k + ' q ' + same(q.text))) : []));
    (D.sections || []).forEach((s) => (s.rows || []).forEach((r) => {
      const a = first.get(same(r.title)); if (!a) { first.set(same(r.title), r); return; }
      const has = new Set(facts(a)), by = new Map(lines(a));
      if (r.source === 'doc' || !facts(r).every((x) => has.has(x)) || !lines(r).every((x) => by.has(x[0]))) return;
      twins.add(r);
      /* Not enumerable: the page data that is saved to Zime stays as it was. */
      lines(r).forEach((x) => { const g = by.get(x[0]); if (!g.also) Object.defineProperty(g, 'also', { value: [], configurable: true, writable: true }); if (g.also.indexOf(x[1].id) < 0) g.also.push(x[1].id); });
    }));
  };
  const idsOf = (lines) => lines.flatMap((g) => [g.id].concat(g.also || []));
  const link = (t, u) => { if (!safe(u)) return el('span', '', t); const a = el('a', '', t); a.href = u; a.target = '_blank'; a.rel = 'noopener noreferrer'; return a; };
  const btn = (t, cls, fn) => { const b = el('button', 'z-btn ' + (cls || ''), t); b.type = 'button'; b.onclick = fn; return b; };
  const sidesOf = (r) => SIDES.filter((k) => r[k] && (r[k].say || (r[k].quotes || []).length || (r[k].rep && r[k].rep.followed)));
  const custOf = (x) => (x.quotes || []).filter((q) => q.role !== 'rep');
  /* How far reps followed the line, as three counts: [label, key in rep.followed]. The page and the exports use this one list. */
  const FOL = [['Followed', 'followed'], ['Partially followed', 'partly'], ['Not followed', 'notFollowed']];
  /* A rep reply as a quote of its own. It never takes the customer's name or time: with no speaker it is "Rep", with no
     time of its own it has none. */
  const REP = 'Rep';
  const replyOf = (q) => Object.assign({}, q, q.reply, { role: 'rep', speaker: q.reply.speaker || REP, sec: q.reply.sec == null ? null : q.reply.sec, noTime: q.reply.sec == null, reply: null });
  const repsOf = (x) => (x.quotes || []).flatMap((q) => (q.role === 'rep' ? [q] : q.reply && q.reply.text ? [replyOf(q)] : []));
  /* The deals behind each of the three counts: {followed: [ids], partly: [ids], notFollowed: [ids]}, or null when the data
     does not say. First rep.followed.byState. Else the state Zime puts on each rep reply (reply.followed), the best
     one per deal, as Zime counts. Either is used only when it gives every count its exact number of deals. */
  const RANK = { followed: 3, partly: 2, notFollowed: 1 };
  const splitOf = (x) => {
    const f = x.rep && x.rep.followed; if (!f) return null;
    const ok = (m) => (m && typeof m === 'object' && FOL.every((s) => Array.isArray(m[s[1]]) && m[s[1]].length === (f[s[1]] || 0)) ? m : null);
    const best = {}, m = { followed: [], partly: [], notFollowed: [] };
    (x.quotes || []).forEach((q) => { const c = q.reply && q.reply.followed; if (RANK[c] && !(RANK[best[q.dealId]] >= RANK[c])) best[q.dealId] = c; });
    Object.keys(best).forEach((id) => m[best[id]].push(id));
    return ok(f.byState) || ok(m);
  };

  /* Zime tools */
  function fail(e) {
    if (e && e.case) return e;
    let code = String((e && (e.code || e.error || e.name)) || ''), m = String((e && e.message) || '');
    const i = m.indexOf('{'); if (i >= 0) { try { const j = JSON.parse(m.slice(i)); code += ' ' + (j.error || j.code || ''); m = j.message || m; } catch (x) { /* keep the text as it is */ } }
    const both = code + ' ' + m;
    /* One case per thing the viewer can do about it. The codes are Claude's own, then the Zime server's. */
    const c = /nothing_approved|nothing_to_publish|no approved/i.test(both) ? 'nothing_approved'
      : /not_in_manifest|consent_required/i.test(code) ? 'declined'
        : /approval_required/i.test(code) ? 'approval'
          : /held_export/i.test(code) ? 'held'
            : /response_too_large/i.test(code) ? 'too_large'
              : /cancelled/i.test(code) ? 'timeout'
                : /server_not_connected|server_not_found|selection_required|not_granted|capability_disabled|capability_removed/i.test(both) ? 'not_added'
                  : /needs_reauth|unauthori[sz]ed/i.test(both) ? 'signed_out'
                    : /blocked_by_policy/i.test(code) ? 'blocked'
                      : /forbidden|admin_required/i.test(both) ? 'no_right'
                        : /invalid_argument|invalid_date_range|file_not_saved/i.test(code) && m ? 'refused'
                          : /server_unavailable|upstream_error|rate_limited|timeout|timed out|abort/i.test(both) ? 'no_answer' : 'other';
    /* held: Claude's own sentence for the viewer. refused: the server's own sentence. */
    return { case: c, message: MSG[c] || (c === 'held' && m) || (c === 'held' ? MSG.not_added : c === 'refused' ? m : 'Zime could not do that' + (m ? ': ' + m.slice(0, 200).replace(/\.$/, '') : '') + '. Nothing was saved.') };
  }
  const vid = () => (D.version && D.version.id) || undefined;
  const DECISION = { approved: 'approve', rejected: 'reject', pending: 'undo' };
  /* The arguments each tool takes, as the server registers them. */
  const ARGS = {
    build: ['kind', 'subject', 'subject_id', 'start_date', 'end_date', 'outcomes', 'stages', 'mode', 'document_id', 'product', 'confirm'],
    status: ['kind', 'version_id'],
    save: ['kind', 'subject', 'title', 'build_id', 'built_at', 'content', 'subject_type', 'subject_id', 'stage', 'change_summary'],
    get: ['kind', 'subject', 'subject_type', 'subject_id', 'version_id', 'stage', 'start_date', 'end_date', 'product', 'quotes', 'outline'],
    versions: ['kind', 'subject', 'subject_type', 'subject_id', 'stage'],
    diff: ['kind', 'version_id', 'against'],
    review: ['kind', 'version_id', 'decisions', 'all_pending'],
    restore: ['kind', 'version_id'],
    publish: ['kind', 'version_id', 'confirm'],
    newData: ['kind', 'version_id'],
  };
  const READS = ['get', 'versions', 'diff', 'status', 'newData'];
  const card = () => D.kind === 'battle_card';
  const base = () => String((D.links && D.links.base) || '').replace(/\/+$/, '');
  const abs = (u) => (safe(u) ? u : base() && /^\/(?!\/)/.test(u || '') ? base() + u : '');
  const some = (v) => (Array.isArray(v) && v.length ? v : undefined);
  /* The page's own scope: a battle card is named by its competitor and counted in its date range and product; a
     playbook or learning path is named by subject, type and stage. */
  const scope = () => {
    const s = O.subject || D.subject || {}, r = D.range || {}, id = s.id == null || String(s.id).length > 40 ? undefined : String(s.id);
    if (!card()) return { kind: D.kind, subject: s.name, subject_type: s.type, stage: s.stage, save_id: id };
    return { kind: D.kind, subject: s.name, subject_id: id, start_date: r.from && r.to ? day(r.from) : undefined, end_date: r.from && r.to ? day(r.to) : undefined, product: product() };
  };
  /* One product the user typed can stand for several product names. The words every name shares bring the same
     names back, and Z.build checks the answer. */
  const products = () => some(D.closedDeals && D.closedDeals.products) || [];
  const product = () => {
    if (typeof D.product === 'string' && D.product) return D.product;
    const p = products(), has = (n, w) => (' ' + n.toLowerCase().replace(/[^a-z0-9]+/g, ' ') + ' ').indexOf(' ' + w + ' ') >= 0;
    return p.length < 2 ? p[0] : p[0].toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim().split(' ').filter((w) => p.every((n) => has(n, w))).join(' ') || p[0];
  };
  Z.server = 'Zime';
  Z.call = async (name, args) => {
    if (!mcp) throw fail({ code: 'server_not_connected' });
    const all = Object.assign(scope(), args), send = {};
    if (name === 'save') all.subject_id = all.save_id;
    ARGS[name].forEach((k) => { if (all[k] !== undefined && all[k] !== null && all[k] !== '') send[k] = all[k]; });
    let p;
    /* Only a read gets a time limit: a call that is cut off may still have run. */
    try { p = (await mcp.callTool(Z.server, TOOLS[name], send, READS.indexOf(name) < 0 ? { cache: false } : { cache: false, signal: AbortSignal.timeout(120000) })).payload; } catch (e) { throw fail(e); }
    if (typeof p === 'string') { try { p = JSON.parse(p); } catch (e) { /* plain text */ } }
    if (!p || typeof p !== 'object') return p;
    if (p.error || p.status === 'error' || p.status === 'no_match') throw fail({ code: p.error || p.code || p.status, message: p.message || (p.status === 'no_match' ? 'Zime found no match for this name' : '') });
    if (p.status === 'multiple_matches') throw Object.assign(fail({ message: 'Zime found more than one match for this name' }), { candidates: p.candidates || [] });
    return p.data !== undefined ? p.data : p.items !== undefined ? p.items : p;
  };
  Z.ver = (v) => ({ id: v.version_id || v.id, number: v.number, state: v.state || 'draft', by: v.built_by || '', at: v.built_at || '', summary: v.summary || '' });
  /* A battle card outline carries no decisions, so its lines are read from the full answer with no quotes. */
  Z.get = (a) => Z.call('get', { version_id: a && a.versionId, outline: (a && (a.outline || (a.lines && !card()))) || undefined, quotes: a && a.lines && card() ? 0 : 10 });
  Z.versions = () => Z.call('versions', {}).then((r) => ((r && r.versions) || []).map(Z.ver).sort((a, b) => b.number - a.number));
  Z.diff = (a) => Z.call('diff', { version_id: a.versionId, against: a.baseId }).then((r) => ({
    added: (r.added || []).map((x) => x.title || x), removed: (r.removed || []).map((x) => x.title || x), unchanged: r.unchanged || 0,
    changed: (r.changed || []).map((x) => (typeof x === 'string' ? { what: x } : { rowId: x.rowId, what: FIELD[x.field] || cap(String(x.field || 'Text')), before: String(x.before || ''), after: String(x.after || '') })) }));
  Z.review = async (a) => {
    if (a.all) return ((await Z.call('review', { version_id: vid(), all_pending: a.decision === 'rejected' ? 'reject' : 'approve' })) || {}).lines || [];
    const ids = [...new Set(a.ids)], out = [];
    /* One call takes at most 200 decisions. */
    for (let i = 0; i < ids.length; i += 200) {
      const r = await Z.call('review', { version_id: vid(), decisions: ids.slice(i, i + 200).map((id) => (a.text !== undefined ? { id, decision: 'edit', edited_text: a.text } : { id, decision: DECISION[a.decision] })) });
      out.push(...((r && r.lines) || []));
    }
    return out;
  };
  const FIELD = { title: 'Title', text: 'Text' };
  Z.restore = (a) => Z.call('restore', { version_id: a.versionId }).then(Z.ver);
  Z.publish = (a) => Z.call('publish', { version_id: vid(), confirm: a.confirm ? true : undefined }).then((r) => ({ counts: r.counts || {}, where: r.appears_in || '', replaces: !!r.replaces_earlier, url: r.open_in_zime || abs(r.open_path || (a.confirm && D.links && D.links.open_path) || '') }));
  Z.newData = () => Z.call('newData', { version_id: vid() }).then((r) => ({
    since: day(r.built_at || D.builtAt), calls: r.new_calls ? r.new_calls.count : null, reason: r.reason || '', upToDate: r.up_to_date === true,
    callItems: ((r.new_calls && r.new_calls.items) || []).map((c) => ({ t: c.deal_name || 'Call', sub: ZP.fmtDate(c.date), url: abs(c.path) })),
    changed: (r.deals && r.deals.changed) || [], dealsChanged: r.deals ? (r.deals.changed || []).length : null, dealsNew: r.deals ? (Array.isArray(r.deals.new) ? r.deals.new.length : r.deals.new || 0) : 0,
    document: r.document ? !!r.document.changed : null }));
  Z.save = (data, summary) => Z.call('save', { title: String(O.title()).slice(0, 200), build_id: data.build_id, built_at: data.builtAt, change_summary: summary ? String(summary).slice(0, 300) : undefined, content: data }).then(Z.ver);
  /* The same card again: range, deal pick, product and document come from the page data, so a refresh never builds
     another card. The document of the first answer is sent again with the yes. */
  let planDoc;
  Z.build = async (a) => {
    const f = D.filter || {}, doc = D.document || {}, m = { redline: 'redline', upload: 'upload', document: 'redline' }[D.mode] || 'build';
    const args = { confirm: a.confirm ? true : undefined, outcomes: some(f.outcomes), stages: some(f.stages), mode: m, document_id: m === 'build' ? undefined : doc.id || doc.document_id || (a.confirm && planDoc) || undefined };
    if (m === 'upload' && !args.document_id) args.mode = 'redline';
    let r;
    try { r = await Z.call('build', args); } catch (e) {
      /* Several card files in Zime Documents: take the one this card was checked against, by name. */
      const hit = args.mode !== 'build' && !args.document_id && doc.name ? (e.candidates || []).filter((x) => x.document_id && (x.file_name === doc.name || x.title === doc.name)) : [];
      if (hit.length !== 1) throw e.candidates && args.mode !== 'build' ? fail({ message: 'Zime Documents holds more than one battle card file for this competitor. Refresh from your Claude chat and pick the file there' }) : e;
      r = await Z.call('build', Object.assign(args, { document_id: hit[0].document_id }));
    }
    const want = products(), got = (r.product && r.product.names) || [];
    if (want.length && typeof D.product !== 'string' && (got.length !== want.length || want.some((n) => got.indexOf(n) < 0))) throw fail({ message: 'this card is limited to ' + want.join(', ') + ' and Zime no longer finds exactly these products. Refresh from your Claude chat' });
    if (!a.confirm) planDoc = r.document_id;
    return { versionId: r.version_id, credits: r.cost ? r.cost.credits : null, available: r.cost && r.cost.credits_available != null ? r.cost.credits_available : null, deals: r.selection ? r.selection.deals : null, calls: r.selection ? r.selection.calls : null };
  };
  Z.status = (a) => Z.call('status', { version_id: a.versionId }).then((r) => ({ failed: r.status === 'failed' || r.status === 'cancelled', done: r.status === 'completed' || r.status === 'partial' }));

  /* Small parts */
  ZP.el = el; ZP.link = link; ZP.btn = btn; ZP.plural = plural; ZP.safe = safe; ZP.cap = cap; ZP.SIDES = SIDES; ZP.SRC = SRC; ZP.list = list; ZP.cut = cut; ZP.replyOf = replyOf;
  ZP.sideLabel = (k) => (SIDE[k] ? SIDE[k][1] : '');
  ZP.why = () => (wait ? 'Connecting to Zime...' : !mcp ? 'Zime is not connected in your Claude.' : viewing ? 'Go back to the current version to review.' : '');
  ZP.na = () => el('span', 'z-na', 'N/A');
  /* The cells of a table row read from the user's document. */
  ZP.cells = (t) => String(t || '').split(' | ');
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
    if (r.text) c1.append(ZP.clamp(r.source === 'doc' ? ZP.cells(r.text).join('\n') : r.text));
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
      /* The learning cell holds suggestions only, never a call quote. With none it is left out, heading and all. */
      const own = (x.learning || []).length, tail = last && (r.learning || []).length, c4 = cell(4, i, k);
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
      else if (!f) c3.append(ZP.na());
      if (!x.say && !cust.length) c2.append(ZP.na());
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
      if (!own && !tail) c4.append(ZP.na());
      if (own) { c4.append(topRow(el('span', 'z-lh ' + k, SIDE[k][1]))); learn(c4, x.learning); }
      if (tail) ZP.learning(c4, r.learning);
    });
    return e;
  };
  /* The source label every row shares, or ''. It then stands once, in the table heading. */
  const oneSource = (rows) => (rows.length && rows.every((r) => r.source === rows[0].source) ? (rows[0].source === 'web' ? SRC.web : '') : '');
  ZP.oneSource = oneSource;
  /* A column that is empty in every row of the table is left out, heading and cells. */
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