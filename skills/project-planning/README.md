---
version: v0.2
updated: 2026-12-02
---

# Project Planning v0.2
Self-contained prompt-driven planning skill. Invoke /project-planning or request new-project planning. No sibling skill is required.
SKILL.md is the entry point; modules are loaded on demand and templates are optional output seeds. The planning state is stored in the target project's workspace, not the skill directory.
This version is a textual workflow, not an executable graph engine or web app. The example demonstrates the intended semantics. Runtime integration and automated validation are future work.
The module text was independently authored for this project using general planning patterns; no external skill source is bundled. Before public release verify provenance and licensing, remove private environment details, and run the host's privacy checks.

기획 변경 시 후속 산출물과 승인 유효성을 함께 확인한다. 세션 재개는 상태 파일의 정본 링크·버전·필수 미결정부터 시작한다.


## 변경이력
| 버전 | 날짜 | 변경 내용 | 근거 |
|---|---|---|---|
| v0.1.1 | 2026-12-02 | 기존 독립형 초안(직전 판 보존) | 기존 파일 |
| v0.2 | 2026-12-02 | 변경 영향·완료 조건·실행 증거의 처리 구체화 | 사용자 계속 개발 요청 |
