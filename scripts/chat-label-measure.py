# 상담 안내 말풍선 수치 재기. 쓰는 법: python scripts/chat-label-measure.py ref|mine [주소]   → JSON 을 표준 출력으로
# 조건: 1280×800, 배율 1, 크로미움(창을 띄워서 — 기준 화면의 채널톡은 창 없는 브라우저에서 뜨지 않는다). 기준 = https://21gram.co.kr/ 의 안내 말풍선
# 기준 수치표: docs/reference/chat-label.ref.json
import sys, json
from playwright.sync_api import sync_playwright
which = sys.argv[1]; url = sys.argv[2] if len(sys.argv) > 2 else 'https://21gram.co.kr/'
SEL = {'ref': dict(box='button[class*=PCLabelButton__LabelButton]', text='[class*=PCLabelButton__TextWrapper]', title='[class*=PCLabelButton__Title]', status='[class*=LabelButtonStatus__Status]', statusText='[class*=LabelButtonStatus__Status] span', dot='[class*=LabelButtonStatus__Status] svg', closeArea='[class*=PCLabelButton__CloseButtonArea]', close='[class*=PCLabelButton__CloseButton-]', closeIcon='[class*=PCLabelButton__CloseButton-] svg', launcher='button'),
       'mine': dict(box='.chat-label-main', text='.chat-label-text', title='.chat-label-title', status='.chat-label-status', statusText='.chat-label-status span', dot='.chat-label-status svg', closeArea='.chat-label-close-area', close='.chat-label-close', closeIcon='.chat-label-close svg', launcher='.chat-open')}[which]
JS = """(sel) => { const e = document.querySelector('#ch-plugin-entry > div'); const root = (e && (e.shadowRoot || e.__sr)) || document; const out = {};
  for (const [k, s] of Object.entries(sel)) { const el = root.querySelector(s); if (!el) { out[k] = null; continue; } const c = getComputedStyle(el), r = el.getBoundingClientRect(), n = (v) => Math.round(v * 10) / 10;
    out[k] = { w: n(r.width), h: n(r.height), right: n(innerWidth - r.right), bottom: n(innerHeight - r.bottom), left: n(r.left), top: n(r.top), display: c.display, position: c.position, gap: c.gap, alignItems: c.alignItems,
      fontSize: c.fontSize, fontWeight: c.fontWeight, lineHeight: c.lineHeight, letterSpacing: c.letterSpacing, color: c.color, background: c.backgroundColor, radius: c.borderRadius, padding: c.padding, margin: c.margin, border: c.border, shadow: c.boxShadow, textAlign: c.textAlign, opacity: c.opacity, cursor: c.cursor, text: (el.innerText || '').trim() }; }
  return out; }"""
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=False, args=['--window-position=-2400,0']); ctx = br.new_context(viewport={'width': 1280, 'height': 800}, device_scale_factor=1)
    ctx.add_init_script("const o = Element.prototype.attachShadow; Element.prototype.attachShadow = function (i) { const r = o.call(this, { ...i, mode: 'open' }); this.__sr = r; return r; };")
    p = ctx.new_page(); p.goto(url, wait_until='load'); out = {}
    for i in range(80):
        p.wait_for_timeout(500)
        out = p.evaluate(JS, SEL)
        if out.get('box') and out['box']['w'] > 0: break
    # 기준 화면의 말풍선은 떴다가 몇 초 뒤(또는 스크롤하면) 사라진다: 보이는 동안 0.3초 간격으로 두 번 재서 같을 때의 값을 쓴다
    for _ in range(6):
        p.wait_for_timeout(300); again = p.evaluate(JS, SEL)
        if not again.get('box'): break
        same = again['box'] == out['box']; out = again
        if same: break
    p.mouse.move(out['box']['left'] + 40, out['box']['top'] + 30); p.wait_for_timeout(500); hov = p.evaluate(JS, SEL)
    out['hover'] = {k: {a: hov[k][a] for a in ('background', 'opacity', 'shadow') if hov[k][a] != out[k][a]} for k in ('box', 'close', 'closeArea') if hov.get(k) and out.get(k)} if hov.get('box') else '못 잼'
    print(json.dumps(out, ensure_ascii=False, indent=1)); br.close()
