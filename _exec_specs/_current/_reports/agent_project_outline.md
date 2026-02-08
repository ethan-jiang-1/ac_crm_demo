# Agent Project Outline (Working Notes)

Generated: 2026-02-08
Scope: quick orientation for current repo; non-authoritative.

## Project snapshot
- Product: B2B CRM for software integrators with distributed sales teams.
- Architecture: FastAPI backend (Python 3.11, SQLAlchemy async) + React frontend (TS, Vite, AntD).
- Data: PostgreSQL 16 + Redis 7 (local install, no Docker).

## Key files read
- CLAUDE.md (root)
- frontend/CLAUDE.md
- backend/CLAUDE.md
- SPEC_AI_AGENT_CONTROL.md
- _sys/ENTRY_BUILD_EXEC_SPECS.md
- _sys/agentic_coding/ExecSpec_Execution_Runbook.md
- _exec_specs/_current/README.md
- _exec_specs/_current/master/ExecSpecMasterConstraints.md
- _exec_specs/_current/master/ExecSpecMasterDashboard.md
- _exec_specs/_current/master/ExecSpecMasterPlan.md

## ExecSpec status (from dashboard)
- Phase: B in_progress.
- Phase A: WS00-WS03 completed; WS10 integration checkpoint skipped.
- In progress: WS04 QUOT (~75%), WS05 SALE (~45%), WS08 REPT (~65%).
- Completed with tech debt: WS02/WS03 (async tests), WS06/WS07 (frontend tests).
- Pending: WS09 MOBILE, WS11 INTEGRATION_FINAL.

## Known gaps (high level)
- Quotes: PDF export + share links + version compare.
- Sales: Opportunity model + pipeline UI + AI prediction/reminders.
- Analytics: AI insights service (or rule-based fallback).
- Frontend: missing actions on several list pages; test coverage gaps.
- Infra: async test infrastructure fixes for backend.

## Pointers for next work
- ExecSpec master plan: _exec_specs/_current/master/ExecSpecMasterPlan.md
- ExecSpec dashboard: _exec_specs/_current/master/ExecSpecMasterDashboard.md
- Iteration board: _exec_specs/_current/_iteration_control/work_items.md
