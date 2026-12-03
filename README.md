# Project Planner

Independent AI-assisted project planning skill / 독립형 AI 프로젝트 기획 스킬.

Current baseline: v0.2.0 (prompt-driven workflow, not an executable application).

## Installation / 사용법
Copy the entire `skills/project-planning/` directory to your agent's supported skills location (for Claude Code, `.claude/skills/project-planning/`). Invoke `/project-planning` or explicitly ask the agent to read [SKILL.md](skills/project-planning/SKILL.md). Host support varies. No sibling skill or external service is required; an AI agent with file access is needed.

## Workflow
Discovery → decisions → feasibility → specification → architecture → roadmap → review → approval. Decisions are revisited across phases. Store state in the target workspace. Track goals, requirements, acceptance criteria, designs, tasks and tests by ID. Never claim tests passed without evidence.

## Documentation
- [Skill](skills/project-planning/SKILL.md)
- [Example](skills/project-planning/examples/mini-game.md)
- [Architecture](docs/architecture.md)
- [Roadmap](docs/roadmap.md)
- [Upstream references](docs/upstream.md)
- [Public overview](docs/index.html)

## Testing
- [Verification guide](tests/README.md): structural checks, 16 agent-behavior scenarios, and evaluation-harness unit tests.
- Run `python tests/validate_structure.py`, `python tests/evaluate.py validate`, and `python -m unittest discover -s tests -v`.
- Fixture and harness checks do not establish actual agent performance; behavioral runs require separate evidence.

## Limitations
No executable graph engine, web app, automatic AI integration or proven runtime compatibility yet. The example is illustrative, not a tested product. See [CHANGELOG](CHANGELOG.md) and [LICENSE](LICENSE).
