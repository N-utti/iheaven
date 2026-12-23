export const TEL = '1577-5474';
export const BOOKING = 'https://booking.naver.com/booking/6/bizes/173803/items/3216198';
export const ADDRESS = '경상남도 김해시 생림면 생림대로928번길 10-5';
export const NAVER_PLACE = 'https://map.naver.com/p/entry/place/1832268892';
// 부산 상담소(지점). 네이버 플레이스 지점 등록 때 이 주소·번호가 신청서와 글자 그대로 같아야 서류가 면제된다
export const BUSAN_ADDRESS = '부산 수영로 231 센추리21오피스텔 1433호';
export const BUSAN_TEL = '010-8844-5599';
// 상담 창 「다른 방법으로 문의」. 주소를 넣으면 아이콘이 나타난다(비어 있으면 숨김)
export const KAKAO = '';
// 상담 창 스위치. 상담 서버가 없는 곳(GitHub Pages)에서 빌드할 때 PUBLIC_CHAT=off 로 끈다(.github/workflows/deploy.yml)
export const CHAT = import.meta.env.PUBLIC_CHAT !== 'off';
export const INSTAGRAM = '';
// 장례 구성 3가지(5kg 이하 · 부가세 별도). 첫 화면 · 장례비용 쪽이 같이 쓴다. 바꾸면 guide-cost · faq · llms.txt 도 같이
export const PLANS = [
  { name: '헤븐 장례', price: '250,000', items: ['염습', '단독 추모실', '종교용품', '국화 헌화 (생화)', '개별화장', '기본 청자 유골함'] },
  { name: '헤븐 고급 장례', price: '450,000', items: ['헤븐 장례 구성 전체', '고급 수의', '고급 오동나무관', '청자 유골함'], featured: true },
  { name: '헤븐 최고급 장례', price: '1,000,000', items: ['헤븐 장례 구성 전체', '최고급 수의', '최고급 오동나무관', '무지개 유골함', '헤븐 하우스', '원목 액자'] },
];
