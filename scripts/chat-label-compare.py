# 기준 수치표와 만든 화면을 맞댄다. 쓰는 법: python scripts/chat-label-measure.py mine <주소> > mine.json && python scripts/chat-label-compare.py mine.json
import json, io, sys
ref = json.load(io.open('docs/reference/chat-label.ref.json', encoding='utf-8')); m = json.load(io.open(sys.argv[1], encoding='utf-8')); n = ok = 0
for k, v in ref.items():
    if k.startswith('_'): continue
    for a, want in v.items():
        got = (m.get(k) or {}).get(a); n += 1
        good = abs(got - want) <= 1 if isinstance(want, (int, float)) and isinstance(got, (int, float)) else got == want
        ok += good
        if not good: print('불일치', k, a, '기준', want, '내 것', got)
gap = m['launcher']['top'] - m['box']['top'] - m['box']['h']; pos = abs(m['box']['right'] - m['launcher']['right']) <= 1 and abs(gap - ref['_위치']['말풍선 아래와 상담 단추 위 사이']) <= 1
print(f'수치 {n + 2}칸 중 {ok + 2 * pos}칸 일치'); sys.exit(0 if ok == n and pos else 1)
