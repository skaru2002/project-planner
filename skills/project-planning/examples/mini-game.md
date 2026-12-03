# Example: miniature puzzle game
Illustrative only; no real user decisions or revenue claims.
G-001: player can finish a short puzzle offline.
D-001: offline-only MVP (accepted, example).
D-002: save mechanism (depends on D-001, accepted: local file).
REQ-001: restore unfinished puzzle after reopening; links G-001,D-002.
AC-001: Given a saved puzzle, when reopened, then tile positions match saved state.
A-001: local serialization; links REQ-001,D-002.
TASK-001: implement save and restore; links A-001,REQ-001.
TC-001: restart and compare tile positions; links AC-001,TASK-001.
Change simulation: switching D-001 to cloud sync marks D-002, REQ-001, AC-001, A-001, TASK-001, TC-001 stale; unrelated display-theme decision remains unchanged.
Advertising is outside this example's MVP; a separate decision is needed before integration.
