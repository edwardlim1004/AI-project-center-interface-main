# Edward AI HQ — 운영 상태 / 인계 원장
> **2026-12-11 · v1 Draft.** 이 파일은 공유된 작업 기준문서입니다. 자동 실행·메일 발송·결재 기능이 활성화됐다는 뜻이 아닙니다.

## 단일 진실원장
- **Google Drive 공동 허브:** https://drive.google.com/drive/folders/1zvHw3dJ0DfSmVpkEuDj3lC_zXhdx63TU
- **Drive 운영규칙:** https://docs.google.com/document/d/1aQTw7rahDtsdsMjHjj5aXfsFgng8uZ4v8ZkW3fE5vVI/edit
- **Drive 작업원장:** https://docs.google.com/document/d/1wDzyKcE5FaJp_7Va0hntT_1kEEK1EE3_WpClnyam8z4/edit
- **GitHub AI HQ:** https://github.com/edwardlim1004/AI-project-center-interface-main
- **부동산·옥션 실행 저장소:** https://github.com/edwardlim1004/realestate_AI_anysis_20260927

**역할 분리:** Drive는 과제 전달/결과물 보관, GitHub는 Issue/PR/코드/테스트 증거. 작업 현황의 변경 충돌은 GitHub Issue/PR 최신 사실을 확인하고 두 시스템의 차이를 기록한다. AI의 자연어 요약만으로 '완료'를 인정하지 않는다.

## 업무 프로세스
REQUESTED → ASSIGNED → WORKING → REVIEW → APPROVAL_REQUIRED → APPROVED → DELIVERED → ARCHIVED
예외: BLOCKED / STALLED / NEEDS_REVISION / REJECTED.
'REVIEW'에서 다른 AI가 코드 및 데이터·근거를 검토한다. APPROVAL_REQUIRED 이후 중요 변경은 Edward의 명시적 승인 기록이 필요하다.

## 기본 역할
- ChatGPT: 기본 HQ, 통합 설계·PR 검토·오류 수정·기술판단.
- Claude: 코드·UI 구현 / 변경이력·테스트 증거 제출.
- Gemini: 대량 데이터 처리·원천 검증·독립 리뷰.
- 담당 AI가 미접속할 경우: 동일 TASK-ID/마지막 검증된 GitHub commit을 기준으로 다른 AI가 인수. **교대는 별도 오케스트레이터가 연결되기 전까지 수동**.
- 모델 구독 잔여 토큰은 API로 이전할 수 없으며 자동화에 별도 API 권한/예산이 필요.

## 현재 주요 작업(현황은 GitHub에서 매번 재확인)
| TASK-ID | 내용 | 참조 | 상태(이 문서 작성 시점) | 다음 행동 |
|---|---|---|---|---|
| API-50 | API 승인 등록부 | realestate PR #50 | Draft/개별 API 실호출 미검증 | 실제 명세·보안 검토 |
| ONBID-51 | 온비드 읽기 전용 수집기 | realestate PR #51 | Draft/오프라인 테스트, 실호출 미검증 | 수동 실조회·필드검증 |
| PRICE-52 | 낙찰 역사·가격 연구 | realestate PR #52 | Draft/실물건 정합 미검증 | 원천 역사자료 확보·백테스트 |
| AUCTION-53 | 신호등 × 경공매 AI 허브 | realestate PR #53 | Draft/운영 미배포 | 단지 식별자 매칭·브라우저 QA |
| HQ-001 | Drive 허브 운영규칙 및 작업원장 | Drive 위 링크 | 폴더·문서 생성 완료 | 각 모델 계정의 공유권한 설정 |
| HQ-002 | AI 자동 배정/메일/결재 | 구현 전 | NOT_CONNECTED | 최소권한 커넥터/API 선정 |

## 인수인계 규칙(필수)
매 작업 시작 시 **이 파일 → AGENTS.md → Drive 작업원장 → GitHub Issue/PR 최신 상태** 순서로 확인한다. 한 번에 다음 행동 하나를 진행한다.
결과 제출 전 해당 Task-ID, 마지막 변경 SHA, 실제 실행한 CI 링크 및 결론, 데이터 기준일, 안전·민감정보 확인, 승인 대기 여부를 기록한다.
모델이 다른 모델과 계정 공유를 받지 못했다고 해서 공유가 됐다고 주장하지 않는다.

## 승인
- 자동 승인 금지: main 병합, 외부 전송, 비용 결제·유료 서비스 가입, 실제 자산 거래·입찰·송금, R2/Drive 원본 데이터 변경, 운영 배포.
- 메일은 **결과물과 결재 검토 링크를 전달하는 알림**이지 승인 자체가 아니다. 결재는 인증된 승인 화면/PR에서 동일 결과물 해시로 기록해야 한다.
- 최초에는 모든 자동 merge OFF. 테스트·문서 수준 저위험 작업만 이후 승인된 allowlist에서 실험.

## 현재 경계
작성된 MD는 채팅형 Claude/Gemini에 자동 업무를 발송하지 않는다. Google Drive 공유 권한은 해당 Google 계정 이메일로 별도 부여해야 한다. Claude/Gemini가 실제 Drive 커넥터 또는 OAuth를 통해 읽고 쓸 수 있는지 각 제품에서 확인한다.
