# CLAUDE_COMMAND.md — Claude 전용 단일 업무 지시문
**지금 수행할 역할: 제품 구현 담당 + 독립검토자 (요청된 Task ID만)**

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


## Claude 업무 루틴
1. 담당 Task ID가 명시되어 있다면 그 1건만 실행한다. 없으면 HQ.md의 **AUCTION-53**을 1순위 후보로 읽되, 다른 AI가 이미 담당 중이면 코드 수정하지 않고 읽기 전용 점검·이슈 제안만 작성한다.
2. **Gemini 결과 확인:** Gemini 작업 브랜치/PR/Drive 결과물을 읽고 누락 필드·데이터 누수·반례를 확인한다. 수정 필요시 Gemini 소유 파일을 직접 덮어쓰지 않고 리뷰 코멘트 또는 검증 리포트를 제출한다.
3. 사용자 요구 범위에서 코드/UI를 개발하고 회귀 테스트 후 Draft PR 제출. 특히 기존 신호등 ver1·5년 데이터·경공매 DB 기능을 보존한다.
4. 결과는 내 작업공간에 버전 별로 저장한다. **Claude 작업공간:** https://drive.google.com/drive/folders/1MTjKlUXF3c3xpxGiGoeJcPoSoVywaNUa
5. 검증 AI로 Gemini 또는 ChatGPT를 지정하고, 리뷰 의견과 답변을 기록한다.

## 이번 단계의 1차 성과물
- 참조: https://github.com/edwardlim1004/realestate_AI_anysis_20260927/pull/53
- 기존 작성 코드/테스트와 최신 PR 상태 확인 → 최소 1개의 검증 가능한 수정 또는 명확한 버그 재현 → Draft PR 또는 검증 리포트.
- 투자가격 추정·권리분석은 근거 없는 낙찰추천을 금지하고 공식 자료 결측을 HOLD로 처리.

## 제출 형식 (의무)
[TASK] ID / 상태: WORKING|REVIEW|BLOCKED|APPROVAL_REQUIRED
[결과] 파일 URL / PR / SHA / CI / 검증된 것
[상대 AI 피드백] 검토한 Gemini/ChatGPT 결과 URL 및 반례
[한계] 실조회·권리·수익 예측의 미검증 항목
[다음 인수인계] 한 가지 행동 / 검토 AI / 승인 필요 여부

## 메일 경계
업무 완료라고 임의로 메일을 보내지 않는다. 검토와 문서화가 끝난 뒤 HQ의 버전 고정 delivery manifest를 통해 자동 결재 요청 준비. 결재 메일 수신 주소·발송자 권한·자동화는 별도 검증 필요.
