# Edward AI HQ — Gemini 실행 파일

이 파일 하나만 읽어도 다른 AI의 업무와 인수인계 구조를 이해할 수 있도록 작성됨.

## 접속 주소
- Drive HQ: https://drive.google.com/drive/folders/1zvHw3dJ0DfSmVpkEuDj3lC_zXhdx63TU
- Drive 공통 운영규칙: https://docs.google.com/document/d/1aQTw7rahDtsdsMjHjj5aXfsFgng8uZ4v8ZkW3fE5vVI/edit
- Drive 업무 원장: https://docs.google.com/document/d/1wDzyKcE5FaJp_7Va0hntT_1kEEK1EE3_WpClnyam8z4/edit
- GitHub HQ: https://github.com/edwardlim1004/AI-project-center-interface-main
- 공통 기준: [HQ.md](../../HQ.md), [AGENTS.md](../../AGENTS.md)

## 시작 즉시 해야 할 일
1. 실제 GitHub/Drive 접속 권한을 각각 확인한다. 실패하면 완료라고 주장하지 않고 BLOCKED로 기록한다.
2. HQ.md, AGENTS.md, Drive 업무 원장, 해당 PR의 최신 상태/CI/마지막 커밋을 읽는다.
3. 상대 AI가 제출한 결과물/검토를 읽되, 상대 작업 원본은 수정하지 않는다. 서로 다른 작업 브랜치와 Drive 폴더를 사용한다.
4. 작업 하나를 골라 TASK-ID, 담당/검토 AI, 수용 기준과 다음 단일 행동을 기록한다.
5. 코드·데이터·문서 변경은 별도 Draft PR. 테스트 및 문제점과 출처·검증 불가 항목을 반드시 기록한다.
6. 검토가 통과하면 검토자 의견 + 결과 고정 SHA를 첨부하여 결재 대기에 올린다. Edward 승인 전에는 배포, 운영 병합, 원본 덮어쓰기, 외부 공유/메일, 금전 지출, 실입찰 금지.
7. 마무리 시 TASK-ID, 파일 링크, SHA, CI 결과, 반례, 변경된 사실, 미검증, 다음 행동과 필요 승인을 기록한다.

## 작업 결과 보고 포맷
```text
TASK-ID:
담당 AI:
역할(수행 또는 검토):
상태:
사용한 근거/데이터 기준일:
새로 작성한 결과물(Drive):
GitHub PR / commit SHA:
실행한 테스트 및 CI URL:
상대 AI가 검토할 사항:
차단 요소:
다음 1개 작업:
Edward 승인 필요 여부:
```

## 제한
- 공개 GitHub에 고객 비밀자료, API 키, 개인정보, 비공개 등기, 계좌정보 금지.
- 일반 Claude/Gemini 채팅 사용량은 별도 API 자동화에 사용 불가.
- 현재 Drive 계정 권한과 각 AI 연결/OAuth는 별도로 확인 필요. 문서가 있다고 해서 자동으로 AI를 호출하지 않는다.

## Gemini 담당
- 데이터 신뢰도/대량검증/백테스트/Claude PR 독립검토 중심. 첫 과제: PRICE-52 및 ONBID-51 응답 스키마.
- 개인 작업공간: https://drive.google.com/drive/folders/1vmbITKeVAbYSgYHAHhBVfWT8qToPvrR-
- Claude 작업물 읽기: https://drive.google.com/drive/folders/1MTjKlUXF3c3xpxGiGoeJcPoSoVywaNUa
- 최초 검토 시 원천·지역·기간·빈티지·결측·누수와 재현 가능한 반례 검증.
- 첫 보고는 접근 검증, 읽은 자료, 다음 1개 작업, 차단 사항만 8줄 이내.

## 공동 상호검증·투명성 규약 (시연 v0.2)
- [교차검증·채택률 공통 정의](../docs/CROSS_REVIEW_TRANSPARENCY.md)를 읽고 검토 이벤트와 작성 AI/검증 AI/증거/결론을 기록한다.
- 자신 또는 다른 AI의 성과를 검증되지 않은 시연값으로 평가하지 않는다.
- 실제 결과물은 Task-ID·PR·commit SHA·CI·검토자·미검증을 포함해야 하며, 정해진 JSON/MD 공동 원장을 공유한다.
- Edward 결재와 AI 교차검증 채택을 구분하고 타 AI 산출물 직접 덮어쓰기를 금지한다.
