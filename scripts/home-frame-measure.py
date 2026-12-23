# 만든 첫 화면을 기준 수치표(docs/reference/home-frame.ref.json)와 맞대 본다. 어긋난 칸이 있으면 종료 코드 1.
# 쓰는 법: python scripts/home-frame-measure.py http://127.0.0.1:4342/index.html
#   하위 쪽: python scripts/home-frame-measure.py http://127.0.0.1:4342 docs/reference/sub-frame.ref.json
# 재는 대상은 data-ref="<칸 이름>" 이 붙은 요소(없으면 수치표의 sel). 조건: 1440x900 · 배율 1 · 동작 줄이기 켬
import json, sys, pathlib
from playwright.sync_api import sync_playwright
base = sys.argv[1]
ref_path = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(__file__).parent.parent / 'docs/reference/home-frame.ref.json'
ref = json.loads(ref_path.read_text(encoding='utf-8'))
# 수치표가 한 쪽짜리면 {cells}, 여러 쪽이면 {pages: {쪽 이름: 칸들}} (그때 첫 인자는 사이트 주소)
pages = {base.rstrip('/') + '/' + name: cells for name, cells in ref['pages'].items()} if 'pages' in ref else {base: ref['cells']}
TOL = {'size': 0.01, 'weight': 0, 'radius': 0, 'ls': 0, 'lh': 0.1, 'w': 1, 'h': 1, 'x': 1}
JS = """(cells) => Object.fromEntries(Object.entries(cells).map(([k, c]) => {
  const els = [...document.querySelectorAll(c.sel || `[data-ref="${k}"]`)];
  if (!els.length) return [k, null];
  const e = els[0], r = e.getBoundingClientRect(), s = getComputedStyle(e);
  return [k, { size: parseFloat(s.fontSize), weight: +s.fontWeight, lh: parseFloat(s.lineHeight), ls: parseFloat(s.letterSpacing) || 0, color: s.color,
    radius: parseFloat(s.borderTopLeftRadius), w: r.width, h: r.height, x: r.left, xs: els.map((el) => el.getBoundingClientRect().left) }];
}))"""
n = bad = 0
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for url, cells in pages.items():
        p = br.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
        p.route('**/api/chat/**', lambda r: r.abort()); p.emulate_media(reduced_motion='reduce'); p.goto(url); p.wait_for_timeout(500)
        got = p.evaluate(JS, cells); p.close(); pn = pb = 0
        for name, want in cells.items():
            for key, v in want.items():
                if key == 'sel': continue
                pn += 1; g = got[name]
                if g is None: ok, have = False, '요소 없음'
                elif key == 'color': have = g['color']; ok = have == v
                elif key == 'xs': have = [round(x, 1) for x in g['xs']]; ok = len(have) == len(v) and all(abs(a - b) <= 1 for a, b in zip(have, v))
                else: have = round(g[key], 3); ok = abs(have - v) <= TOL[key] + 1e-6
                if not ok: pb += 1; print(f'어긋남 {url.rsplit("/", 1)[-1]} {name}.{key}: 기준 {v} / 만든 것 {have}')
        if len(pages) > 1: print(f'  {url.rsplit("/", 1)[-1]}: {pn}칸 중 {pn - pb}칸 일치')
        n += pn; bad += pb
    br.close()
print(f'수치 {n}칸 중 {n - bad}칸 일치')
sys.exit(1 if bad else 0)
