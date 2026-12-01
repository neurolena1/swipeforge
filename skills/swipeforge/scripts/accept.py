#!/usr/bin/env python3
"""Acceptance check of a finished carousel. Prints ONE line per slide (ok or a list of issues) + contact.png.
Usage: python3 accept.py out [--card card.json] [--nick @handle]
card.json: {"colors":["#FCF7EB","#151311",...]}  (style card colors taken with a pipette)
--nick: the handle that must be on every slide; without it, the script only checks that the handle looks the same everywhere.
Blocks (cards, plates, pictures, CTA) keep margins too: 80 px (16:9: 120), 90 at the bottom; a full-bleed background does not count.
Headings (except the cover) sit on 1-2 left edges and at most 3 heights, so they do not jump while swiping.
No gaps between neighboring blocks larger than 10% of the slide height; no empty band (from pixels) larger than 15% between the first and last content.
An SVG picture covers at least 2.5% of the slide (otherwise remove it); parts of an SVG picture must not leave its frame.
Text in a .prompt block (prompt, template, command) is counted separately: up to 45 words.
One heading look (case/alignment/font) and one picture type (raster or SVG) for the whole carousel.
Text must not run onto other blocks (.box, .frame, svg, img); blocks must not overlap.
Decoration (svg.stk or .deco) must not overlap text, plates or the handle (its box is shrunk by 12% for the check).
Then runs readable.py (all text: size, contrast from pixels, clashing colors, empty band at the bottom).
Assumes: <section class="slide">, h2 = headings, p = text, .nick, optional .src .box .chip .lbl
Thresholds follow the slide size: width>=1500 -> 16:9 (margins 120, h2 96-140, text>=40), else (margins 80, h2 72-110, text>=34)."""
import asyncio, json, re, sys
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image
args = sys.argv[1:]
d = Path(args[0]); card = None; nick = None
if '--card' in args: card = json.loads(Path(args[args.index('--card') + 1]).read_text())['colors']
if '--nick' in args: nick = args[args.index('--nick') + 1]
JS = r"""
() => {
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); const a = m[1].split(',').map(Number); return {r:a[0], g:a[1], b:a[2], a: a.length > 3 ? a[3] : 1}; };
  const lum = c => { const f = v => { v/=255; return v <= .03928 ? v/12.92 : Math.pow((v+.055)/1.055, 2.4); }; return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b); };
  const bgOf = el => { for (let e = el; e; e = e.parentElement) { const c = parse(getComputedStyle(e).backgroundColor); if (c.a > .9) return c; } return {r:255,g:255,b:255,a:1}; };
  const out = [];
  document.querySelectorAll('.slide').forEach(s => {
    const sr = s.getBoundingClientRect();
    const items = [...s.querySelectorAll('h2, p, .nick, .src, .chip, .acc, .lbl')].map(el => {
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el), bx = el.closest('.box');
      let inset = null; if (bx) { const b = bx.getBoundingClientRect(); inset = Math.min(r.left-b.left, b.right-r.right, r.top-b.top, b.bottom-r.bottom); }
      const l1 = lum(parse(cs.color)), l2 = lum(bgOf(el));
      return {el, fw: parseInt(getComputedStyle(el).fontWeight) || 400, tag: el.tagName, cls: el.className, prompt: !!el.closest('.prompt'), text: el.innerText.replace(/\s+/g,' ').trim(), x: r.left-sr.left, y: r.top-sr.top, r: r.right-sr.left, b: r.bottom-sr.top,
        inset, fs: parseFloat(cs.fontSize), cr: (Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05),
        over: el.scrollHeight > el.clientHeight + parseFloat(cs.fontSize)*0.25};
    });
    const pairs = [];
    for (let i = 0; i < items.length; i++) for (let j = i+1; j < items.length; j++) {
      const A = items[i], B = items[j]; if (A.el.contains(B.el) || B.el.contains(A.el)) continue;
      if (A.x < B.r && B.x < A.r && A.y < B.b && B.y < A.b) pairs.push(A.text.slice(0,16)+' x '+B.text.slice(0,16));
    }
    const tx = [...s.querySelectorAll('h2, p, .nick, .src, .box, .cta')].map(e => ({e, r: e.getBoundingClientRect()}));
    s.querySelectorAll('.stk, .deco').forEach(d => {
      const q = d.getBoundingClientRect(), m = q.width * .12;
      const a = {l: q.left+m, r: q.right-m, t: q.top+m, b: q.bottom-m};
      tx.forEach(({e, r}) => { if (e.contains(d) || d.contains(e)) return;
        if (a.l < r.right && r.left < a.r && a.t < r.bottom && r.top < a.b) pairs.push('decoration x ' + (e.innerText||'').replace(/\s+/g,' ').trim().slice(0,16)); });
    });
    const blocks = [...s.querySelectorAll('.box, .frame, img, svg')].filter(e => !e.closest('.stk,.deco') && !e.matches('.stk,.deco') && !(e.tagName.toLowerCase()==='svg' && e.parentElement.closest('svg')) && !(e.tagName.toLowerCase()==='svg' && e.closest('.frame,.box')) && !(e.tagName.toLowerCase()==='img' && e.closest('.frame,.box')));
    const nm = e => (e.innerText||'').replace(/\s+/g,' ').trim().slice(0,16) || e.tagName.toLowerCase();
    for (let i = 0; i < blocks.length; i++) { const q = blocks[i].getBoundingClientRect();
      tx.forEach(({e, r}) => { if (e.contains(blocks[i]) || blocks[i].contains(e) || e.matches('.box,.cta')) return;
        if (q.left < r.right - 2 && r.left < q.right - 2 && q.top < r.bottom - 2 && r.top < q.bottom - 2) pairs.push('block ' + nm(blocks[i]) + ' x ' + nm(e)); });
      for (let j = i+1; j < blocks.length; j++) { if (blocks[i].contains(blocks[j]) || blocks[j].contains(blocks[i])) continue; const w = blocks[j].getBoundingClientRect();
        if (q.left < w.right - 2 && w.left < q.right - 2 && q.top < w.bottom - 2 && w.top < q.bottom - 2) pairs.push('block ' + nm(blocks[i]) + ' x block ' + nm(blocks[j])); }
    }
    const h2 = s.querySelector('h2'); let head = null;
    let hpos = null; if (h2) { const hr = h2.getBoundingClientRect(); hpos = [Math.round(hr.left - sr.left), Math.round(hr.top - sr.top)]; const c = getComputedStyle(h2); head = [c.textTransform, c.textAlign === 'start' ? 'left' : c.textAlign, c.fontFamily.split(',')[0]].join('/'); }
    let raster = 0, vector = 0; const A = sr.width * sr.height;
    s.querySelectorAll('img, svg').forEach(e => { if (e.closest('.stk,.deco') || (e.tagName.toLowerCase()==='svg' && e.parentElement.closest('svg'))) return;
      const q = e.getBoundingClientRect(), a = q.width * q.height / A; if (a < .08) return;
      if (e.tagName.toLowerCase() === 'img') raster += 1; else vector += e.querySelector('image') ? 0 : 1, raster += e.querySelector('image') ? 1 : 0; });
    s.querySelectorAll('*').forEach(e => { const bi = getComputedStyle(e).backgroundImage; if (bi && /data:image\/(png|jpe?g|webp)|url\(.*\.(png|jpe?g|webp)/i.test(bi)) { const q = e.getBoundingClientRect(); if (q.width*q.height/A > .08) raster += 1; } });
    s.querySelectorAll('svg[viewBox]').forEach(sv => { if (sv.closest('.stk,.deco') || sv.parentElement.closest('svg')) return;
      const vb = sv.viewBox.baseVal, q = sv.getBoundingClientRect(); if (!vb || !vb.width) return;
      const par = (sv.getAttribute('preserveAspectRatio') || '').includes('slice'), k = par ? Math.max(q.width/vb.width, q.height/vb.height) : Math.min(q.width/vb.width, q.height/vb.height);
      const W2 = vb.width*k, H2 = vb.height*k, L = q.left + (q.width-W2)/2, T = q.top + (q.height-H2)/2;
      const box = {l: Math.max(L, q.left), t: Math.max(T, q.top), r: Math.min(L+W2, q.right), b: Math.min(T+H2, q.bottom)};
      let cut = 0; sv.querySelectorAll('path,circle,ellipse,rect,polygon,line,g>*').forEach(e => { if (e.tagName==='g') return; const r = e.getBoundingClientRect(); if (r.width*r.height > W2*H2*.5) return;
        if (r.left < box.l-4 || r.top < box.t-4 || r.right > box.r+4 || r.bottom > box.b+4) cut++; });
      if (cut) pairs.push('picture clipped at its edge: ' + cut + ' elements');
      if (W2 * H2 < sr.width * sr.height * .025) pairs.push('picture too small: ' + Math.round(Math.sqrt(W2*H2)) + ' px'); });
    { const fl = [...s.children].filter(e => !e.matches('.pat,.nick,.stk,.deco') && getComputedStyle(e).position !== 'absolute' && !(e.children.length === 0 && !e.innerText.trim() && getComputedStyle(e).backgroundColor.match(/rgba\(0, 0, 0, 0\)|transparent/))).map(e => e.getBoundingClientRect()).sort((a, b) => a.top - b.top);
      for (let i = 1; i < fl.length; i++) { const g = fl[i].top - fl[i-1].bottom; if (g > sr.height * .1) pairs.push('gap between blocks ' + Math.round(g) + ' px'); } }
    { const M = sr.width >= 1500 ? 120 : 80, MBb = 90;
      s.querySelectorAll('.card,.box,.prompt,.art,.frame,.cta,.chip,img,svg').forEach(e => {
        if (e.closest('.stk,.deco,.pat,.bgpat,.nick') || (e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg,.art,.frame,.icon,.box,.card')) || (e.tagName.toLowerCase() === 'img' && e.closest('.art,.frame,.box,.card'))) return;
        const r = e.getBoundingClientRect(), x0 = r.left - sr.left, x1 = sr.right - r.right, y0 = r.top - sr.top, y1 = sr.bottom - r.bottom;
        if ([x0, x1, y0, y1].filter(v => v < 2).length >= 2 && !(e.innerText || '').trim()) return;  // full-bleed background
        if (x0 < M - 1 || x1 < M - 1 || y0 < 80 - 1 || y1 < MBb - 1) pairs.push('block near the edge (margin <' + M + ' px): ' + ((e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 16) || e.tagName.toLowerCase()));
      }); }
    out.push({id: s.id, hpos, head, raster, vector, w: sr.width, h: sr.height, items: items.map(({el, ...x}) => x), pairs});
  });
  const fams = new Set();
  document.querySelectorAll('.slide').forEach((s, si) => {
    const sr = s.getBoundingClientRect(), w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT); let n;
    while (n = w.nextNode()) { if (n.textContent.trim() && !n.parentElement.closest('style,script,svg')) fams.add(getComputedStyle(n.parentElement).fontFamily.split(',')[0].trim().replace(/["']/g, '')); }
  });
  return {slides: out, fams: [...fams], faces: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family+' '+f.weight)};
}
"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 2200, 'height': 1600})
        await pg.goto((d / 'carousel.html').resolve().as_uri()); await pg.evaluate('document.fonts.ready')
        data = await pg.evaluate(JS); await b.close(); return data
data = asyncio.run(main())
wc = lambda t: len([w for w in re.split(r'\s+', t) if re.search(r'\w', w)])
bad = 0; nicks = []
heads = sorted(set(s['head'] for s in data['slides'] if s['head']))
if len(heads) > 2: print('ISSUE headings look different across slides:', heads[:4]); bad += 1
def _groups(v, tol):
    g = []
    for x in sorted(v):
        if not g or x - g[-1][-1] > tol: g.append([x])
        else: g[-1].append(x)
    return g
hp = [s['hpos'] for s in data['slides'][1:] if s.get('hpos')]  # the cover is not counted
if len(hp) >= 3:
    gx, gy = _groups([p[0] for p in hp], 8), _groups([p[1] for p in hp], 16)
    if len(gx) > 2: print('ISSUE headings start at different edges (they jump while swiping):', [g[0] for g in gx][:5]); bad += 1
    if len(gy) > 3: print('ISSUE headings sit at different heights (they jump while swiping):', [g[0] for g in gy][:5]); bad += 1
R = sum(s['raster'] for s in data['slides']); V = sum(s['vector'] for s in data['slides'])
if R and V: print(f'ISSUE mixed picture styles: photo/raster in {R}, drawn SVG in {V} places; keep one style'); bad += 1
print('fonts loaded:', sorted(set(data['faces'])))
loaded = {f.rsplit(' ', 1)[0].strip('"\'') .lower() for f in data['faces']}
miss = [f for f in data['fams'] if f.lower() not in loaded and f.lower() not in ('sans-serif', 'serif', 'cursive', 'monospace', 'system-ui', 'fantasy')]
if miss: print('ISSUE fonts not embedded (the text falls back to the viewer\'s system font):', miss[:4], '-> embed them with fonts.py'); bad += 1
html = (d / 'carousel.html').read_text(encoding='utf-8')
ext = [u for u in re.findall(r'https?://[^\s"\')]+', html) if 'w3.org' not in u]
if ext: print('ERROR offline: external URLs', ext[:3]); bad += 1
for s in data['slides']:
    wide = s['w'] >= 1500
    MX, MT, MB = (120, 80, s['h'] - 90) if wide else (80, 80, s['h'] - 90)
    H1, H2, PM = (96, 140, 40) if wide else (72, 110, 34)
    iss = []; hw = pw = qw = 0; has_nick = False
    for i in s['items']:
        if i['tag'] == 'H2':
            hw += wc(i['text'])
            if not H1 <= i['fs'] <= H2: iss.append(f"h2 {i['fs']:.0f}px")
        elif i['tag'] == 'P' and 'nick' not in i['cls'] and 'src' not in i['cls']:
            if i.get('prompt'): qw += wc(i['text'])
            else: pw += wc(i['text'])
            if i['fs'] < PM: iss.append(f"text {i['fs']:.0f}px<{PM}")
        if 'nick' in i['cls'] and (nick is None or nick in i['text']): has_nick = i['text']
        if i['x'] < MX - .5 or i['r'] > s['w'] - MX + .5 or i['y'] < MT - .5 or i['b'] > MB + .5: iss.append(f"margins {i['text'][:14]!r}")
        if i['inset'] is not None and i['inset'] < 28: iss.append(f"plate inset {i['inset']:.0f}px {i['text'][:14]!r}")
        if i['over']: iss.append(f"overflow {i['text'][:14]!r}")
        if i['cr'] < (3 if (i['fs'] >= 48 or (i['fs'] >= 38 and i.get('fw', 400) >= 700)) else 4.5) and i['text']: iss.append(f"contrast {i['cr']:.1f} {i['text'][:14]!r}")
    if hw > 8: iss.append(f'heading {hw} words>8')
    if pw > 25: iss.append(f'text {pw} words>25')
    if qw > 45: iss.append(f'prompt/template {qw} words>45')
    if nick and not has_nick: iss.append('no handle ' + nick)
    nicks.append(has_nick)
    iss += ['overlap ' + p for p in s['pairs']]
    bad += bool(iss); print(s['id'], f'h2 {hw} w | text {pw} w |', '; '.join(iss) or 'ok')
if len(set(nicks)) > 1: print('ISSUE the handle differs or is missing on some slides:', sorted(set(map(str, nicks)))[:3]); bad += 1
pngs = sorted(d.glob('slide-*.png'))
def empty_band(f):  # longest run of near-empty rows between the first and last content, from pixels
    im = Image.open(f).convert('L'); sm = im.resize((im.width // 4, im.height // 4)); w, h = sm.size; px = sm.load()
    x0, x1 = int(w * .12), int(w * .88)
    from collections import Counter
    bg = Counter(px[x, y] for y in range(h // 6, h - h // 6, 3) for x in range(x0, x1, 3)).most_common(1)[0][0]
    empty = [all(abs(px[x, y] - bg) < 14 for x in range(x0, x1)) for y in range(h)]
    rows = [y for y in range(int(h * .06), int(h * .90)) if not empty[y]]
    best = run = 0
    for y in range(rows[0], rows[-1]) if rows else []:
        run = run + 1 if empty[y] else 0; best = max(best, run)
    return best * 4, im.height
for k, f in enumerate(pngs, 1):
    g, hh = empty_band(f)
    if g > hh * .15: print(f's{k} empty band {g}px inside the slide (between blocks or inside a stretched block): move content up, enlarge it or add a picture'); bad += 1
if pngs:
    if card:
        px = []
        for f in pngs: px += list(Image.open(f).convert('RGB').resize((270, 338)).getdata())
        rgb = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
        for h in card:
            c = rgb(h); n = sum(1 for q in px if max(abs(q[k]-c[k]) for k in range(3)) <= 14)
            if n < len(px) * 0.0004: print(f'PALETTE: color {h} barely appears in the PNGs'); bad += 1
        near = lambda q: any(max(abs(q[k]-rgb(h)[k]) for k in range(3)) <= 40 for h in card)
        from collections import Counter
        extra = Counter((q[0]//16*16, q[1]//16*16, q[2]//16*16) for q in px if not near(q)).most_common(3)
        if extra and extra[0][1] > len(px) * 0.01: print('PALETTE: noticeable colors outside the card:', ['#%02X%02X%02X' % e[0] for e in extra if e[1] > len(px) * 0.01])
    th = [Image.open(f).convert('RGB') for f in pngs]; tw = 360; th = [im.resize((tw, int(im.height * tw / im.width))) for im in th]
    cols = 4; rows = -(-len(th) // cols); W = Image.new('RGB', (tw * cols, th[0].height * rows), '#888')
    for k, im in enumerate(th): W.paste(im, ((k % cols) * tw, (k // cols) * th[0].height))
    W.save(d / 'contact.png'); print('contact.png ready: look at it (clipped tails, meaning of pictures, space above the handle, one CTA)')
import subprocess
r = subprocess.run([sys.executable, str(Path(__file__).with_name('readable.py')), str(d), '--quiet'], capture_output=True, text=True); print(r.stdout.strip() or r.stderr.strip()[-300:]); bad += r.returncode
print('RESULT:', 'issues found' if bad else 'automatic checks passed')
