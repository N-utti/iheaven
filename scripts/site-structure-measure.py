# 쪽의 구조(메뉴 · 구역 · 글자 수치)를 읽는다. 쓰는 법: python scripts/site-structure-measure.py <주소> <결과.json> [화면사진.png]
# 조건: 1440×900, 배율 1, 크로미움. 기준 = https://21gram.co.kr/
import sys, json, io
from playwright.sync_api import sync_playwright
url, out = sys.argv[1], sys.argv[2]; shot = sys.argv[3] if len(sys.argv) > 3 else None
JS = r"""() => { const n = (v) => Math.round(v * 10) / 10, vis = (e) => { const r = e.getBoundingClientRect(), c = getComputedStyle(e); return r.width > 1 && r.height > 1 && c.visibility !== 'hidden' && c.display !== 'none' && +c.opacity > 0.05; };
  const st = (e) => { const c = getComputedStyle(e), r = e.getBoundingClientRect(); return { tag: e.tagName.toLowerCase(), x: n(r.left), y: n(r.top + scrollY), w: n(r.width), h: n(r.height), fontFamily: c.fontFamily.slice(0, 60), fontSize: c.fontSize, fontWeight: c.fontWeight, lineHeight: c.lineHeight, letterSpacing: c.letterSpacing, color: c.color, textAlign: c.textAlign, bg: c.backgroundColor, radius: c.borderRadius, padding: c.padding, border: c.borderTopWidth + ' ' + c.borderTopColor }; };
  const own = (e) => [...e.childNodes].filter((x) => x.nodeType === 3).map((x) => x.textContent.trim()).join(' ').trim();
  const texts = []; for (const e of document.querySelectorAll('body *')) { if (['SCRIPT', 'STYLE', 'NOSCRIPT', 'SVG', 'PATH'].includes(e.tagName.toUpperCase())) continue; const t = own(e); if (t.length >= 2 && vis(e)) texts.push({ ...st(e), text: t.slice(0, 90) }); }
  const imgs = [...document.querySelectorAll('img')].filter(vis).map((e) => { const r = e.getBoundingClientRect(); return { x: n(r.left), y: n(r.top + scrollY), w: n(r.width), h: n(r.height), radius: getComputedStyle(e).borderRadius, fit: getComputedStyle(e).objectFit, src: (e.currentSrc || e.src).split('/').pop().slice(0, 40), alt: e.alt.slice(0, 40) }; });
  const bgs = [...document.querySelectorAll('body *')].filter((e) => vis(e) && getComputedStyle(e).backgroundImage.includes('url(') && e.getBoundingClientRect().width > 200).map((e) => { const r = e.getBoundingClientRect(); return { x: n(r.left), y: n(r.top + scrollY), w: n(r.width), h: n(r.height), radius: getComputedStyle(e).borderRadius }; });
  const links = [...document.querySelectorAll('header a, nav a, [class*=menu] a, [class*=gnb] a')].filter(vis).map((e) => ({ ...st(e), text: e.innerText.trim().slice(0, 30), href: e.getAttribute('href') })).filter((l) => l.text);
  const btns = [...document.querySelectorAll('a, button')].filter((e) => vis(e) && e.innerText.trim() && (getComputedStyle(e).backgroundColor !== 'rgba(0, 0, 0, 0)' || getComputedStyle(e).borderTopWidth !== '0px')).map((e) => ({ ...st(e), text: e.innerText.trim().slice(0, 30) }));
  const tables = [...document.querySelectorAll('table')].filter(vis).map((t) => ({ ...st(t), rows: t.rows.length, cols: t.rows[0] ? t.rows[0].cells.length : 0, cell: t.rows[0] && t.rows[0].cells[0] ? st(t.rows[0].cells[0]) : null }));
  return { width: innerWidth, pageHeight: document.documentElement.scrollHeight, bodyFont: getComputedStyle(document.body).fontFamily, bodyColor: getComputedStyle(document.body).color, bodyBg: getComputedStyle(document.body).backgroundColor, texts, imgs, bgs, links, btns, tables }; }"""
with sync_playwright() as pw:
    br = pw.chromium.launch(); p = br.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
    p.goto(url, wait_until='load'); p.wait_for_timeout(2500)
    h = p.evaluate('document.documentElement.scrollHeight')
    for y in range(0, h, 600): p.evaluate(f'scrollTo(0, {y})'); p.wait_for_timeout(250) # 스크롤해야 나타나는 것들을 깨운다
    p.evaluate('scrollTo(0, 0)'); p.wait_for_timeout(800)
    d = p.evaluate(JS); io.open(out, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
    if shot: p.screenshot(path=shot, full_page=True)
    print('pageHeight', d['pageHeight'], 'texts', len(d['texts']), 'imgs', len(d['imgs']), 'bgs', len(d['bgs']), 'links', len(d['links']), 'tables', len(d['tables'])); br.close()
