# AI HQ 완료 알림 자동 발송 계약 (안전한 초기 설계)

## 실행 경계
- Gmail 계정은 ChatGPT에 연결되어 있어 **대화 중 이메일 발송은 가능**하지만, 이것이 GitHub Actions의 무인 발송 권한을 제공하지 않는다.
- 별도 Gmail API OAuth **gmail.send** 범위로 발급된 refresh token을 HQ 저장소 Secrets에 등록해야 Workflow가 무인 발송된다.
- 이 자동화는 **검토 완료 후 Edward에게 결재를 요청하는 이메일**을 발송한다. 메일을 보낸다는 사실은 결재 또는 금전 결제가 아니다.
- 누군가 쓴 Draft PR, 불신할 수 있는 브랜치의 코드에는 Gmail Secrets를 노출하지 않는다.

## 이메일 발송 이벤트
1. 서로 다른 AI가 작성하고 검증한 산출물에 대하여 `hq/deliveries/<TASK-ID>.json` 버전고정 매니페스트를 PR로 제출.
2. `validate_delivery.py` 스키마와 증거 URL 확인 및 CI 통과.
3. **Edward가 승인한 PR만 main에 병합**. main에 처음 추가된 delivery manifest만 Workflow가 메일 발송 시도. PR 수정이나 소스 변경만으로는 메일 전송하지 않는다.
4. 메일 제목: `[Edward AI HQ][결재요청][TASK-ID] title`
5. 수신자는 `HQ_NOTIFY_TO` (자기 Gmail 주소로만 허용할 것을 권장). 발신자는 `GMAIL_SENDER`와 OAuth 연결 계정이 일치해야 함.
6. 본문: 결과물 Drive URL / GitHub PR URL / CI URL / 승인 링크(인증된 PR 검토 화면) / 미검증 항목 / 변경 SHA.
7. 실패 시 Actions Job failure로 기록하며 발송 성공으로 표시하지 않는다. 재발송은 메일 중복 수신 가능성 확인 후 명시적 재실행만 허용.

## 필요한 GitHub repository secrets
- `HQ_NOTIFY_TO`: 승인된 수신 이메일 (처음에는 개인 계정으로 고정)
- `GMAIL_SENDER`: 발신 Gmail 주소
- `GMAIL_CLIENT_ID`, `GMAIL_CLIENT_SECRET`, `GMAIL_REFRESH_TOKEN`: Gmail send 전용 OAuth 자격. Google API 콘솔에서 해당 스코프를 발급한 **별도의 값**을 사용한다.
- 절대 공개 Docs, 메일 본문, 로그, 커밋에 비밀키를 넣지 않는다.

## 제한
- Drive 폴더 직접 공유 권한은 각 Google 계정에서 별도로 설정. Claude/Gemini AI 앱도 Drive Connector 지원·OAuth 로그인 필요.
- Workflow는 사용자에게 우편을 **발송할 준비 코드**이며, Secrets 등록과 main 병합, 신뢰된 산출물 매니페스트가 없으면 자동 메일은 보내지지 않는다.
- 유료 결제·송금·실경매 입찰은 절대 실행하지 않는다.
