#!/usr/bin/env bash
# 작업장(레인) 준비 · 실행. Orca 워크트리 안에서 돌린다. 레인마다 포트가 따로라 서로 부딪히지 않는다.
#   bash scripts/lane.sh setup <1~9>   # 한 번: 레인 번호 기록 · (main 에 .env 가 있으면) 복사 · 설치
#   bash scripts/lane.sh dev           # 이 레인 포트로 개발 화면 띄우기 (preview = 빌드 결과 보기)
#   bash scripts/lane.sh info          # 이 레인의 포트 · 주소 보기
# 포트: dev 4321+20N · preview 4322+20N  (N=1 → 4341 · 4342). main 폴더는 기본 4321 을 쓴다.
# 정적 사이트라 DB · 서버가 없다 — 나누는 것은 포트뿐이다.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
lane() { [ -f .lane ] && N="$(tr -d '\r\n' < .lane)" && [[ "$N" =~ ^[1-9]$ ]] || { echo "LANE_NOT_SET_UP: 먼저 setup" >&2; exit 2; }
  DEV=$((4321 + 20 * N)); PREVIEW=$((DEV + 1)); }

case "${1:-}" in
setup)
  N="${2:-}"; [[ "$N" =~ ^[1-9]$ ]] || { echo "LANE_BAD_NUMBER: 레인 번호 1~9" >&2; exit 2; }
  # 워크트리(폴더 사본)의 git 폴더는 .git/worktrees/ 아래에 있다 — 아니면 main 폴더다.
  [[ "$(git rev-parse --absolute-git-dir)" == */worktrees/* ]] || { echo "LANE_NOT_IN_MAIN: main 폴더는 기본 포트를 쓴다" >&2; exit 2; }
  MAIN="$(git worktree list --porcelain | sed -n '1s/^worktree //p')"
  # 포트가 든 설정값이 없어 .env 는 고치지 않고 그대로 가져온다(내용은 출력하지 않는다).
  [ -f "$MAIN/.env" ] && cp "$MAIN/.env" .env && echo "LANE_ENV_COPIED" || echo "LANE_ENV_NONE"
  echo "$N" > .lane
  # Windows 에서 파일 잠김(EBUSY)으로 한 번 실패하는 일이 있다 — 한 번 더 한다.
  npm ci || npm ci
  echo "LANE_SETUP_OK"; bash scripts/lane.sh info ;;
# shortcut: 포트가 이미 쓰이면 astro 가 다음 번호로 넘어간다(다른 레인 포트와 겹칠 수 있음). 같은 번호 레인을 둘 만들지 않으면 생기지 않는다.
dev)     lane; exec npx astro dev --port "$DEV" ;;
preview) lane; npx astro build && exec npx astro preview --port "$PREVIEW" ;;
info)    lane; echo "lane=$N dev=http://localhost:$DEV preview=http://localhost:$PREVIEW" ;;
*) sed -n '2,7p' "$0"; exit 2 ;;
esac
