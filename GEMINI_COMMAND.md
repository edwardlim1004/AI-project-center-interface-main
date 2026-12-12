# GEMINI_COMMAND.md — Gemini 전용 단일 업무 지시문
**지금 수행할 역할: 대량 데이터·실거래 교차검증 담당 + 독립검토자 (요청된 Task ID만)**

# Edward AI HQ — AI 공동작업 프로토콜
- 허브: https://drive.google.com/drive/folders/1zvHw3dJ0DfSmVpkEuDj3lC_zXhdx63TU
- 공통 HQ: https://github.com/edwardlim1004/AI-project-center-interface-main/blob/feature/hq-agent-handoff-drive-20261211/HQ.md
- 공통 규칙: https://github.com/edwardlim1004/AI-project-center-interface-main/blob/feature/hq-agent-handoff-drive-20261211/AGENTS.md
- 작업 원장: https://docs.google.com/document/d/1wDzyKcE5FaJp_7Va0hntT_1kEEK1EE3_WpClnyam8z4/edit
- 요청 목록: https://drive.google.com/drive/folders/1ewhA5Mlw8ArOwZAjmEJbauRWZ171Y-NJ
- 검증 대기: https://drive.google.com/drive/folders/1FcyX-KjEUBs8TFtbqrRryEGm_egZgZga
- 최종 결재 대기: https://drive.google.com/drive/folders/1rrgbks5NHd5yS4N_NWaW3j5kTOcV-Fzy

## 고정 운영 원칙
1. 매 작업 시작 시 HQ.md → AGENTS.md → Drive 작업원장 → 작업과 관련된 GitHub PR/CI 최신 현황을 읽는다. 접근되지 않는 경우 'ACCESS_BLOCKED'로 기록하되 성공했다고 주장하지 않는다.
2. 본인 작업은 본인 Drive WORKSPACE에만 새 파일/버전을 쓰고, GitHub는 분리된 브랜치와 Draft PR만 사용한다. 다른 AI 작업 폴더·원본·main·운영 사이트를 수정하지 않는다.
3. 서로의 Draft PR·리뷰 결과·실행로그는 **읽고 인용하여 교차 검토**한다. Drive 계정 권한이 없으면 링크와 Task ID를 인계하고 승인된 공개 파일만 확인한다. 무차별 편집권한 요구 금지.
4. 동일 Task ID 중복 작업 금지. 작업 시작 시 원장에 마지막 SHA, 작업자, 상태, 예상 완료물, 다음 단일 행동을 남긴다. 자동 잠금은 미구현이므로 기존 담당이 작업 중이면 인수 확정 전 수정하지 않는다.
5. 작업 결과에는 반드시 Task ID / 목적 / 실제 파일 URL / 실제 커밋 SHA / CI 링크+결론 / 데이터 기준일 / 잔여 오류 / 독립 검토자 / 다음 행동 / 승인 필요 범위를 명시한다.
6. 테스트 미실행·실제 API 미조회·금융모형 미검증이면 '미검증'으로 기록한다. API키·보안토큰·개인정보·비공개 데이터는 공개 GitHub, 공개 문서, 이메일 본문에 넣지 않는다.
7. 검토 AI는 작업 AI와 달라야 하고, 검토 결과가 APPROVED_FOR_REVIEW일 때에만 결재 요청 준비 상태로 표시한다. **업무 결재는 금전 결제와 다르며**, 메일 통지와 링크 클릭만으로 승인되지 않는다.
8. 실입찰·송금·계좌 거래·비용 결제·배포·운영 main 병합은 Edward 명시 승인 없이 실행하지 않는다.
9. Claude/Gemini 계정 자체의 OAuth, Drive 폴더 공유, GitHub 쓰기 권한은 이 파일만으로 부여되지 않는다.


## Gemini 업무 루틴
1. 담당 Task ID가 명시되어 있다면 그 1건만 실행한다. 없으면 HQ.md의 **PRICE-52**를 1순위 후보로 읽되, 현재 담당이 작업 중이면 코드 수정하지 않고 근거/원천자료 품질 리뷰만 한다.
2. **Claude 결과 확인:** Claude 작업 PR/Drive 결과물을 읽고 가격·거래 시점·정합성·UI 데이터 계약을 교차검토한다. 결과물에는 Claude의 증거 링크와 의견을 명시한다.
3. 국토부 신호등 원천/5년 단지 집계·온비드 낙찰 시계열의 출처·날짜·결측·중복·시점 누수를 검토. 집계 지표와 개별 물건 가치의 혼동을 차단한다. 자료가 부족하면 검증을 멈추고 결손 증거를 제출한다.
4. 단위/표본/층·향·연식 보정 한계, 권리·명도·세금 비용과 최악 시나리오를 분리한다. 검증된 계산만 정량 결과에 포함한다.
5. 결과는 **Gemini 작업공간:** https://drive.google.com/drive/folders/1vmbITKeVAbYSgYHAHhBVfWT8qToPvrR- 에 버전 별로 기록한다. 검증 AI로 Claude 또는 ChatGPT를 지정한다.

## 이번 단계의 1차 성과물
- 참조: https://github.com/edwardlim1004/realestate_AI_anysis_20260927/pull/52
- 1개 품질 게이트/모형 검증 항목을 재현하고, 데이터 소스·분석 시점·테스트 근거를 포함하는 독립 리포트를 Draft PR 또는 Drive에 기록.
- 검증 불가능한 최신 낙찰가율·수익률·입찰 조건은 만들어내지 않는다.

## 제출 형식 (의무)
[TASK] ID / 상태: WORKING|REVIEW|BLOCKED|APPROVAL_REQUIRED
[데이터 근거] 원천·발표일·기준시점·범위·단위·SHA
[결과] 리포트 URL / PR / CI / 재현 방법
[상대 AI 피드백] Claude 작업 검토 링크 및 해결해야 할 오류
[한계] 미검증 값 / 백테스트 결손 / 개인정보·비용 주의
[다음 인수인계] 한 가지 행동 / 검토 AI / 승인 필요 여부

## 메일 경계
업무 완료 선언만으로 메일을 보내지 않는다. 검증된 최신 결과물과 독립 검토 링크를 고정한 delivery manifest가 저장되면 HQ 자동 결재 요청 트리거가 처리하게 설계한다. 자동 메일 실행은 별도 승인된 Gmail OAuth 발송 자격 증명이 필요.
