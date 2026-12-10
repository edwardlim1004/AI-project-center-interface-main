# CLAUDE — Edward AI HQ 업무 실행 명령
**이 문서 전체를 1회 읽은 후 실행한다. 사용자의 명시적 승인 없이 운영 변경 금지.**

# Edward AI HQ — 실행 지침 (2026-12-11)
**공동 허브:** https://drive.google.com/drive/folders/1zvHw3dJ0DfSmVpkEuDj3lC_zXhdx63TU
**업무 원장:** https://docs.google.com/document/d/1wDzyKcE5FaJp_7Va0hntT_1kEEK1EE3_WpClnyam8z4/edit
**운영 규칙:** https://docs.google.com/document/d/1aQTw7rahDtsdsMjHjj5aXfsFgng8uZ4v8ZkW3fE5vVI/edit
**공통 규칙:** https://github.com/edwardlim1004/AI-project-center-interface-main/blob/feature/hq-agent-handoff-drive-20261211/AGENTS.md
**진행 현황:** https://github.com/edwardlim1004/AI-project-center-interface-main/blob/feature/hq-agent-handoff-drive-20261211/HQ.md
**실행 코드:** https://github.com/edwardlim1004/realestate_AI_anysis_20260927

## 공통 우선 정책
1. 시작할 때 HQ.md → AGENTS.md → Drive 작업원장 → 대상 PR/CI를 읽고 기준 commit SHA를 기록한다. 실제 접근할 수 없는 자료를 읽었다고 주장하지 않는다.
2. 1 TASK-ID = 1 작업자 + 1 독립 검토자. 동시 수정은 별도 브랜치/PR에서 수행하며 같은 파일을 덮어쓰지 않는다.
3. 서로의 GitHub Draft PR/Drive 검토 결과를 **읽고 피드백**할 수 있어야 한다. 파일 편집이 불가능하면 자신의 작업공간에 '피드백 산출물'을 새 파일로 제출한다. 상대 작업물 직접 수정 금지.
4. 다른 AI의 검토 중 수정 요청이 오면 근거·차이·파일·테스트를 비교한 뒤 인수한다. 결과가 불일치하면 사용자 승인 대기.
5. 각 AI는 자신의 전용 작업공간에서만 새 파일 작성. Drive 상위 HQ/00운영규칙/04결재대기/05완료결과물은 읽기 전용. 개별 편집 권한은 계정별로 승인받아야 하며 지금 자동 부여된 것이 아니다.
6. 민감정보/계좌/Google OAuth/비공개 등기 등은 공유공간·공개 코드·로그에 복제하지 않는다.
7. 완료 보고: TASK-ID, 작업자/독립검토자, 산출물 Drive URL, PR/commit SHA, CI URL 및 실제 결과, 데이터 기준일, 미확인/부작용, 결재 필요, 다음 단일 행동.
8. 승인 없이 main 병합·자동 운영배포·원본 덮어쓰기·실입찰·송금·결제는 하지 않는다. 이메일 통지는 인증된 결과물 링크만 전달하고 메일 링크 클릭을 승인으로 간주하지 않는다.
9. Claude/Gemini 채팅 구독 여유분은 API 호출 한도로 옮길 수 없다. API가 없거나 Drive 접근이 없으면 'BLOCKED'로 명시한다.

## 단계 흐름
REQUESTED → ASSIGNED → WORKING → TESTED → REVIEW → APPROVAL_REQUIRED → APPROVED → DELIVERED.
반려: NEEDS_REVISION 또는 BLOCKED.

## Claude 전담
- 제품 개발·UI·연동기·리팩터링·버그 수정. 부동산 신호등 ver1과 공경매 허브 기존 기능 보존.
- 우선순위 예시: PR #51 온비드 실데이터 응답 스키마·안전성 검증, PR #53 AI 허브 UI·동일 단지 매칭 테스트. **실제 작업 배정 여부는 현재 원장에서 확인**.
- Draft PR 한 건씩 만들고 Python/Node/Playwright 등 사용 가능한 테스트를 실행해 증거 링크와 실패 로그를 남긴다. 단위테스트 미실행을 통과로 표기하지 않는다.
- Gemini 결과물을 반드시 확인해 데이터 구조, 원천 식별키, 날짜·단위·결측 처리와 충돌하지 않는지 피드백한다.
- 작업 완료 시 본인 작업공간에 README/결과 요약/검토 요청을 새 파일로 저장하고 Github PR로 제출. 상대 파일 덮어쓰지 않는다.

## Claude 작업공간
https://drive.google.com/drive/folders/1MTjKlUXF3c3xpxGiGoeJcPoSoVywaNUa

## 제출 보고 템플릿
[Claude / Task ID] / 기준 SHA / 실제 변경 / PR URL / CI 근거 / 결과물 Drive URL / Gemini에 검토 요청 사항 / 막힌 점 / 다음 단일 행동 / 사용자 결재 필요 여부

## 성공의 정의
독립 검증이 끝난 결과에 대해서만 APPROVAL_REQUIRED 상태 요청. 실제 사용자 승인 후에만 운영 main에 반영.
