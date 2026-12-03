# Architecture

## Current
Agent → SKILL.md → on-demand modules → optional Markdown templates → target workspace state. The workflow uses stable IDs and explicit dependency links; changed decisions mark downstream items and impacted approvals stale. This is a textual protocol, not a running graph algorithm.

## Proposed
A portable planning core with decision graph, schema validation, local storage and optional provider adapters; a web app and CLI use the same core. Candidate stack: Python/FastAPI, React/TypeScript, SQLite. These are proposals, not existing implementation. Keep integrations optional. Start with a small proof of concept before adding infrastructure.
