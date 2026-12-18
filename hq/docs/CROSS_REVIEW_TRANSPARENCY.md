# Edward AI HQ — AI 상호검증/채택 공개 지표 계약 (시연 v0.2)

**2026-12-11 기준: 설계·시연. 실제 AI 성과 측정이 아님.**

## 공통 원칙
- 모든 AI(ChatGPT, Claude, Gemini)는 같은 Task-ID, 원본 산출물 URL, 검증 이벤트, 테스트 결과, 검토자, 이유, 변경 SHA를 읽을 수 있어야 한다.
- 작성 AI는 자기 결과를 독립 검증한 것으로 주장할 수 없다. 원본 직접 덮어쓰기 없이 별도 Draft PR/검토 의견으로 제출.
- **검토 채택률**은 서로 다른 작성 AI와 검토 AI가 만든 검토 기록 중 상태가 `accepted`인 건수 / (`accepted` + `rejected`) 건수. `pending`은 분모에 넣지 않는다. 동일 작업에 여러 검토가 있으면 리뷰 이벤트 수 기준이며 서로 다른 결과물 수를 뜻하지 않는다.
- **Edward 최종 결재율**은 별도 지표이며 AI 검토 채택률과 혼합해서는 안 된다. 이 데모의 결재 클릭은 전부 가상 이벤트이며 실제 Edward 인증 승인 기록이 아니다.
- 평가할 실제 AI 작업이 없다면 0%가 아니라 `N/A`로 표기한다. 테스트 실패·소스 미확인을 성공으로 간주하지 않는다.
- 승인 이후 변경되는 파일 SHA, 데이터 기준일 변경, 테스트 오류가 발생하면 재검토가 필요하다.

## 데이터 스키마 (공통 인계)
```json
{
  "task": "TASK-ID",
  "author": "Claude",
  "reviewer": "Gemini",
  "result": "accepted|rejected|pending",
  "note": "검증 근거 및 반례",
  "at": "KST timestamp",
  "source_url": "approved source URL",
  "commit_sha": "full 40-digit Git commit hash",
  "ci_url": "workflow result URL",
  "decision_by_edward": null
}
```
실제 운영에서는 변경 불가능한 이벤트 ID·작업 버전·결재 권한을 서버에서 검증해야 한다.

## 공유 및 인계
1. 작성 AI가 자신의 별도 Drive 작업 폴더 / GitHub Draft PR에서 산출물 생성.
2. 다른 AI가 원본 읽기·독립 검증 수행 후 별도 검증 패킷 저장.
3. 공통 HQ 원장에 검증 이벤트 추가. 이 데모에서는 로컬 JSON/MD 내보내기만 지원하고 자동 Drive 동기화는 없음.
4. Edward는 결과물+검증+비용/위험/롤백을 검토해 별도 인증된 결재를 진행.
5. 결과는 결재 메일로 통지될 수 있지만 **메일 열기/버튼 클릭 자체는 결재가 아니다**. 실제 메일 자동 발송/자동 인계 시스템은 아직 운영 연결 전.

## 기존 시스템
- [공동 Google Drive HQ](https://drive.google.com/drive/folders/1zvHw3dJ0DfSmVpkEuDj3lC_zXhdx63TU)
- [HQ.md](../../HQ.md) / [AGENTS.md](../../AGENTS.md)
- [Claude용 인계](../agents/CLAUDE.md) / [Gemini용 인계](../agents/GEMINI.md)
- [기존 사용자 테스트 메일](https://mail.google.com/mail/u/?authuser=edwardlim1004%40gmail.com#all/1a2623a12b7485f9) — 연결된 Gmail 계정에서만 열람 가능

## 시연 화면
`Edward_AI_HQ_Demo_v02.html` : 대화로 전달하는 독립 로컬 HTML 시연 파일 (현재 GitHub 저장소에 업로드되지 않음). 실제 PR 링크와 가상 평가 데이터를 엄격히 구분한다. 브라우저 측 변경은 샘플 데이터에 한정되며 실제 GitHub/Drive/메일을 쓰지 않는다.
