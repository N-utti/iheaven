# 쪽 전체를 찍어 구간별 미리보기를 만든다. 쓰는 법: python scripts/page-shot.py <주소> <결과 폴더> <이름> [폭=1440] [높이=900]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
url, out, name = sys.argv[1:4]; w = int(sys.argv[4]) if len(sys.argv) > 4 else 1440; hh = int(sys.argv[5]) if len(sys.argv) > 5 else 900
with sync_playwright() as pw:
    br = pw.chromium.launch(); p = br.new_page(viewport={'width': w, 'height': hh}); p.route('**/api/chat/**', lambda r: r.abort()); p.emulate_media(reduced_motion='reduce')
    errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200])); p.on('response', lambda r: errs.append(f'{r.status} {r.url[-50:]}') if r.status >= 400 else None)
    p.goto(url); h = p.evaluate('document.documentElement.scrollHeight')
    for y in range(0, h, 600): p.evaluate(f'scrollTo(0,{y})'); p.wait_for_timeout(120)
    # 화면 높이만큼씩 내려가며 찍어 이어 붙인다(전체 쪽 찍기는 화면 높이 단위(100svh)를 쓰는 구역이 늘어나 실제와 달라진다)
    full = Image.new('RGB', (w, h), 'white')
    for y in range(0, h, hh):
        p.evaluate(f'scrollTo(0,{y})'); p.wait_for_timeout(350); top = p.evaluate('scrollY')
        p.screenshot(path=f'{out}/{name}-part.png'); full.paste(Image.open(f'{out}/{name}-part.png').convert('RGB'), (0, top))
    full.save(f'{out}/{name}.png')
    print(name, 'height', h, 'errors', errs[:5], 'overflowX', p.evaluate('document.documentElement.scrollWidth>innerWidth')); br.close()
im = Image.open(f'{out}/{name}.png').convert('RGB'); W, H = im.size; cols = 3 if w > 600 else 6; n = cols * 2; ch = H // n + 1; cw = 500 if w > 600 else 250
for s in range(2):
    sheet = Image.new('RGB', (cw * cols + 10 * (cols - 1), round(ch * cw / W)), 'white')
    for i in range(cols):
        k = s * cols + i; c = im.crop((0, k * ch, W, min(H, (k + 1) * ch))); c = c.resize((cw, max(1, round(c.height * cw / W)))); sheet.paste(c, (i * (cw + 10), 0))
    sheet.save(f'{out}/{name}-sheet{s + 1}.png')
