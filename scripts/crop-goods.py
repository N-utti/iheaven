# 컬렉션 북 스캔(2560x1810)에서 사진 칸만 잘라 public/images/goods 에 넣는다. 글자는 src/goods.js 가 원본
# 쓰는 법: python scripts/crop-goods.py <스캔 폴더> public/images/goods
import sys, os
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
P = 'KakaoTalk_20261220_223414569'
L, R = (169, 297, 1280, 1065), (1313, 297, 2419, 1065)
# 원형 유골함 쪽만 판형이 달라 칸 위치가 다르다
L13, R13 = (338, 374, 1300, 1046), (1323, 374, 2283, 1046)
JOBS = [('', 'rainbow-urn', L, R), ('_01', 'cotton-shroud', L, R), ('_02', 'hanji-urn', L, R), ('_03', 'cheonnyeonpo-shroud', L, R),
        ('_04', 'cheonnyeonpo-urn', L, R), ('_05', 'walnut-square', L, R), ('_06', 'plan-heaven', R, L), ('_07', 'plan-angel', L, R),
        ('_08', 'plan-premium', L, R), ('_09', 'birch-frame', L, R), ('_11', 'house-case', L, R), ('_13', 'walnut-round', L13, R13),
        ('_14', 'walnut-ssdam', L, R), ('_15', 'walnut-dadam', L, R), ('_16', 'best-shroud', L, R), ('_17', 'silk-shroud', L, R),
        ('_18', 'gwangmok-shroud', L, R), ('_20', 'odong-coffin', L, R), ('_21', 'best-odong-coffin', L, R), ('_24', 'cradle', L, R)]
for suf, slug, a, b in JOBS:
    im = Image.open(os.path.join(src, f'{P}{suf}.jpg')).convert('RGB')
    assert im.size == (2560, 1810), (suf, im.size)
    for i, box in enumerate((a, b), 1):
        c = im.crop(box); c = c.resize((880, round(c.height * 880 / c.width)), Image.LANCZOS)  # 화면에 300~440px 로 보여 2배 화면까지
        c.save(os.path.join(dst, f'{slug}-{i}.jpg'), quality=84, optimize=True, progressive=True)
print(len(JOBS) * 2, 'files')
