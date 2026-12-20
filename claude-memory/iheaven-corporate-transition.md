---
name: iheaven-corporate-transition
description: "아이헤븐 법인 전환 작업의 배경, 현재 상태, 다음 단계 문서 위치"
metadata:
  node_type: memory
  type: project
  originSessionId: fb3bf40d-cafd-48ab-bc5a-4f2365649fb3
  modified: 2026-11-21T03:31:58.873Z
---

직원 명의로 만들어진 홈페이지(iheaven.kr)와 관련 계정을 주식회사 아이헤븐 명의로 옮기는 작업이다. 그 직원은 연락이 되지 않는다 (2026-11-20 사용자 설명).

- 다음 단계 할 일 목록: `D:\dev-no2\iheaven\NEXT-STEPS.md` (홈페이지 H1~H9, 마케팅 M1~M8). 작업 시작 전 이것부터 읽는다.
- 폴더: `cloner/` = iheaven.kr 보존본(Next.js, GitHub `N-utti/iheaven` 의 `legacy-iheaven-kr` 가지), `i-heaven-main/` = 운영 사이트 i-heaven.kr (Astro, `main` 가지, 합치면 즉시 배포).
- 법인 정보(사업자등록증 2026-07-02 발급): 대표자 임채윤, 대표 전화 1577-5474.
- 네이버 서치어드바이저는 i-heaven.kr 로 등록했다. 태그는 PR #47 에 있고 2026-11-21 기준 미병합.
- 호스팅 논의(2026-11-21): Vercel·Cloudflare·Supabase 를 비교했고 Cloudflare(+회원 기능 시 Supabase)를 권고했다. 사용자 확정은 아직 없다.

**Why:** 명의가 개인에게 있어 회사가 통제하지 못하는 상황을 해소하는 것이 목적이다.
**How to apply:** 새 계정·서비스는 회사 명의로 만들도록 안내한다. `N-utti/iheaven` 은 공개 저장소이므로 PRD·내부 지침을 올리지 않는다. 운영 사이트를 바꾸는 동작(`main` 병합, 도메인 연결)은 사용자 확인을 받는다.
