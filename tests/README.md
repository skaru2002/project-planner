# Skill verification / 스킬 검증

## Layers
- L1: `python tests/validate_structure.py` checks the distributed files and relative Markdown links.
- L2: `python tests/evaluate.py validate` checks the fixture definitions; `python -m unittest discover -s tests -v` checks the evaluation harness, not an AI model.
- L2 actual behavioral evaluation: 16 fictional, source-based scenarios in [cases.json](cases.json). No agent or API is invoked by CI. Human review remains necessary for artifact quality and evidence.
- L3: plan and implement a small app in a separate workspace, recording the actual outputs and verification evidence. Not implemented here.

## Run an actual evaluation
1. Use `python tests/evaluate.py list` to list cases.
2. Run `python tests/evaluate.py prompt TC-SKILL-001` (repeat for each ID). Supply only the generated prompt and the current skill files to a fresh agent session. Do not provide the fixture file or expected answers. Use the same model/version/configuration for comparisons; record them and the skill commit in a private run log.
3. Collect each actual JSON response in a local JSON object keyed by case ID. For example, the file format is `{"TC-SKILL-001": {"ask_now": ["D-002", "D-004"]}}`. The example is illustrative, not evidence of an agent run.
4. Run `python tests/evaluate.py evaluate private/results.json`. Missing cases count as not-run; incorrect fields, types, missing/extra IDs or incorrect ordered sequences fail. Exit code 0 requires every case to pass.
5. Review original transcripts and output files, particularly unsupported claims, changes to unrelated documents, provenance, and approvals. Never treat a fixture self-test as an agent success. Do not commit private inputs or raw transcripts.

## Release gate
Structure and harness tests must pass. Run all 16 agent cases independently (recommended three repetitions per model/configuration); report per-case results and failures, not just an average. Blocking cases include dependency integrity, confirmed change propagation, approval, traceability and readiness. Fix regressions before declaring behavioral validation complete.

All scenarios are fictional. No agent evaluation or product test has been executed as part of authoring these files.
