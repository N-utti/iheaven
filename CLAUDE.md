# i-heaven-main 작업 규칙

Astro 정적 사이트다. DB · 서버가 없다.

## 레인 쓰는 법

레인 = 작업 1건마다 Orca 워크트리(폴더 사본) 1개 + 에이전트 1개. 레인마다 포트가 따로라 동시에 띄워도 부딪히지 않는다.

```
orca worktree create --name <구역 이름> --agent <claude|codex|antigravity|hermes> --prompt "<할 일>"
bash scripts/lane.sh setup 1      # 그 워크트리 안에서 한 번: 레인 번호 기록 · 설치
bash scripts/lane.sh dev          # 화면 띄우기 (info = 주소 보기 · preview = 빌드 결과 보기)
```

| 레인 N | dev (4321+20N) | preview (4322+20N) |
|---|---|---|
| main 폴더 | 4321 | 4321 (astro 기본) |
| 1 | 4341 | 4342 |
| 2 | 4361 | 4362 |
| 3 | 4381 | 4382 |
| … | … | … |
| 9 | 4501 | 4502 |

- main 폴더(`D:/dev-no2/iheaven/i-heaven-main`)와 그 기본 포트 4321 은 레인이 건드리지 않는다. main 폴더에서 `setup` 하면 거부된다(`LANE_NOT_IN_MAIN`).
- DB 가 없어 DB 분리 단계는 없다. main 폴더에 `.env` 가 생기면 `setup` 이 그대로 복사한다.
- 같은 번호를 두 레인에 주지 않는다(포트가 겹치면 astro 가 다음 번호로 넘어가 옆 레인 포트를 차지할 수 있다).
- 스크립트를 고치면 `bash scripts/lane.test.sh` 를 돌린다.

## 최근 착지

새 대화는 `NEXT-STEPS.md` 맨 위가 가리키는 착지 파일부터 읽는다. 지금: `docs/handoffs/2026-12-20-영수증요청-라이트세일.md`
