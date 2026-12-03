---
name: project-planning
description: 신규 프로젝트 기획, 타당성 검토, 요구사항·설계·실행 계획 및 변경 영향 분석을 수행하고 기획 상태를 재개한다.
user-invocable: true
version: v0.2
updated: 2026-12-02
---

# Project Planning v0.2

독립형 프롬프트 워크플로우. 형제 스킬이나 특정 LLM, 외부 서비스 설치는 필요 없다. 호스트의 AGENTS.md가 있으면 우선 적용한다.

## Start / Resume
대상 프로젝트와 작업 범위를 식별한다. 기존 기획 상태가 있으면 먼저 읽고, 미해결 필수 결정과 stale 항목을 확인한다. 없으면 templates/state.md를 기반으로 상태를 만든다. 프로젝트가 아직 없다면 합의된 기획 작업 폴더를 사용한다. 기존 확정 문서를 덮어쓰지 않는다.
작은 프로젝트는 단일 기획 문서, 큰 프로젝트는 brief/spec/plan 분리 가능. 같은 데이터의 정본은 하나만 유지한다. 상태의 추적성 표는 산출물 위치와 ID의 색인이다.

## Workflow
현재 단계에 필요한 모듈만 상대 경로로 읽는다. 각 단계의 완료 기준을 확인하고 상태 및 다음 작업을 갱신한다. 모듈 누락 시 해당 단계의 완료를 주장하지 않는다.

| Phase | Module |
|---|---|
| 탐색 | [discovery](modules/01-discovery.md) |
| 의사결정(전 단계 공통) | [decisions](modules/02-decisions.md) |
| 타당성 및 범위 | [feasibility](modules/03-feasibility.md) |
| 명세 | [specification](modules/04-specification.md) |
| 설계 | [architecture](modules/05-architecture.md) |
| 실행 계획 | [roadmap](modules/06-roadmap.md) |
| 검토 | [review](modules/07-review.md) |
| 승인 및 초기화 | [finalize](modules/08-finalize.md) |

변경·재개 시에는 의사결정 모듈을 함께 읽는다. 승인된 범위에 영향을 주는 변경은 후속 산출물과 승인의 유효성까지 재검토한다. 소규모는 한 문서의 절로 템플릿을 합쳐도 되며, 동일 내용의 정본을 중복 생성하지 않는다.

Templates: [state](templates/state.md), [brief](templates/brief.md), [spec](templates/spec.md), [plan](templates/plan.md).
Example: [mini-game](examples/mini-game.md).

## Execution boundary
이 버전은 문서 기반 워크플로우이며 그래프 검증을 자동 실행하는 프로그램은 아니다. 사실과 가설, 사용자 승인과 AI 추천을 구분한다. 필수 미결정·blocker·stale 항목이 남으면 착수 완료로 보고하지 않는다. 외부 등록 및 공개는 호스트 승인 규칙에 따른다.

## 변경이력
| 버전 | 날짜 | 변경 내용 | 근거 |
|---|---|---|---|
| v0.1.0 | 2026-12-02 | 초기 초안 | 사용자 요청 |
| v0.1.1 | 2026-12-02 | 독립 모듈 8개, 템플릿 4개, 예제 및 상태 관리 | 독립형 구현 진행 요청 |
| v0.2 | 2026-12-02 | 결정·승인 변경 전파, 보류·재개 규약, 추적·검증 근거를 모듈과 템플릿에 구체화. frontmatter 버전 추가 | 사용자 계속 개발 요청 및 현행 파일 검토 |
