#!/usr/bin/env bash
# scripts/lane.sh 점검 — 임시 저장소에서 돌린다(진짜 main 폴더는 건드리지 않는다).
#   bash scripts/lane.test.sh
set -uo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/lane.sh"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
git init -q "$T" && mkdir "$T/scripts" && cp "$SRC" "$T/scripts/" 2>/dev/null
cd "$T"
fail=0
# check <이름> <기대 종료코드> <출력에 있어야 할 글자> <명령...>
check() { local name="$1" code="$2" want="$3"; shift 3
  local out rc; out="$("$@" 2>&1)"; rc=$?
  if [ "$rc" = "$code" ] && [[ "$out" == *"$want"* ]]; then echo "PASS $name"
  else echo "FAIL $name (종료코드 $rc, 출력: $out)"; fail=1; fi; }

check "main 폴더에서 setup 거부"      2 LANE_NOT_IN_MAIN  bash scripts/lane.sh setup 1
check "레인 번호 0 거부"              2 LANE_BAD_NUMBER   bash scripts/lane.sh setup 0
check "레인 번호 글자 거부"           2 LANE_BAD_NUMBER   bash scripts/lane.sh setup abc
check "setup 전 info 거부"            2 LANE_NOT_SET_UP   bash scripts/lane.sh info
check "setup 전 dev 거부"             2 LANE_NOT_SET_UP   bash scripts/lane.sh dev
echo 3 > .lane
check "포트 계산 N=3 dev 4381"        0 "dev=http://localhost:4381"     bash scripts/lane.sh info
check "포트 계산 N=3 preview 4382"    0 "preview=http://localhost:4382" bash scripts/lane.sh info
echo 9 > .lane
check "포트 계산 N=9 dev 4501"        0 "dev=http://localhost:4501"     bash scripts/lane.sh info
[ "$fail" = 0 ] && echo "LANE_TEST_OK" || { echo "LANE_TEST_FAILED"; exit 1; }
