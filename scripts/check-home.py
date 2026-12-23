# 첫 화면 섹션이 한 화면에 들어오는지 잰다(데스크톱은 휠 한 번에 한 섹션이라 넘치면 아래가 안 보인다).
# 쓰는 법: python scripts/check-home.py http://127.0.0.1:4342 [캡처 저장 폴더]
import sys, os
from playwright.sync_api import sync_playwright
url = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else None
EXPECT = ['now', 'process', 'price', 'signature', 'space', 'trust', 'aftercare', 'location']
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, top, bottom in [('desktop-1440', 1440, 900, 84, 0), ('desktop-1366', 1366, 768, 84, 0), ('mobile-390', 390, 844, 60, 58)]:
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.goto(url, wait_until='networkidle')
        rows = pg.evaluate("""() => [...document.querySelectorAll('main > section[id]')].map(s => {
          const cs = getComputedStyle(s), pad = parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom);
          const inner = [...s.children].reduce((a, c) => a + c.getBoundingClientRect().height + parseFloat(getComputedStyle(c).marginTop) + parseFloat(getComputedStyle(c).marginBottom), 0);
          return [s.id, Math.round(s.getBoundingClientRect().height), Math.round(inner + pad), document.documentElement.scrollWidth]; })""")
        ids = [r[0] for r in rows]
        if ids != EXPECT: print(name, 'ORDER MISMATCH', ids); bad += 1
        room = h - top - bottom
        for sid, height, need, sw in rows:
            over = need - room
            flag = ''
            if sw > w: flag = f' 가로넘침({sw})'; bad += 1
            # 모바일은 자연 스크롤이라 넘쳐도 보인다. 데스크톱만 실패로 센다
            if over > 1 and not name.startswith('mobile'): flag += f' 세로넘침(+{over}px)'; bad += 1
            elif over > 1: flag += f' (한 화면보다 {over}px 김)'
            print(f'{name:13} {sid:10} 높이 {height:5} 내용 {need:5} / 한 화면 {room}{flag}')
        if out:
            for sid in ids:
                pg.evaluate("(id) => { const s = document.getElementById(id); scrollTo({ top: s.getBoundingClientRect().top + scrollY - %d, behavior: 'instant' }); }" % top, sid)
                pg.wait_for_timeout(500); pg.screenshot(path=os.path.join(out, f'{name}-{sid}.png'))
            pg.evaluate("scrollTo({ top: 0, behavior: 'instant' })"); pg.wait_for_timeout(500); pg.screenshot(path=os.path.join(out, f'{name}-hero.png'))
        pg.close()
    b.close()
print('FAIL' if bad else 'PASS', bad)
sys.exit(1 if bad else 0)
