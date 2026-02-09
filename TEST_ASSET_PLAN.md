# Test Asset Plan (Executable)

Date: 2026-02-09
Owner: Codex + Team

## 0) Baseline (Current State)

- Backend tests: 245 passed (pytest)
- Frontend tests: 6 passed (vitest)
- Backend coverage: 73% (full suite)
- Integration tests: 7
- Backend E2E: 3
- Frontend E2E: 6

## 1) Target Distribution (Next 2 Iterations)

- Unit/Service: 70%
- Integration: 20-25%
- E2E (UI + API): 5-10%

Definition: "Integration" means real DB + cross-module flow. "E2E" means full flow with the system running.

## 2) Principles (Investment Strategy)

1. Prioritize risk-heavy flows (money, auth, approval).
2. Use scenario-driven data (same customer appears across quote/order/finance/risk).
3. Add narrow E2E gates before wide UI coverage.
4. Replace low-signal unit tests with high-signal integration tests when stable.
5. Keep tests deterministic (use seed story data and fixed clocks).

## 3) Plan Overview (Step-by-Step)

### Phase A: Contracts + Fixtures (Foundation)

Goal: Make integration/E2E stable and fast.

Status: completed (2026-02-09)

Tasks:
- [x] A1: Add stable seed stories for integration tests (use seed_enhanced stories).
- [x] A2: Add fixtures to load story IDs (customer, quote, order, payment, task, alert).
- [x] A3: Document how to reset seed data for test runs.

Reset guidance:
- Reset core seed data: `backend/venv/bin/python backend/scripts/seed_data.py reset`
- Load story data for integration/E2E: `backend/venv/bin/python backend/scripts/seed_enhanced.py`

Commands:
- backend: `backend/venv/bin/python backend/scripts/seed_enhanced.py`
- backend tests: `backend/venv/bin/python -m pytest backend/tests -q`

Exit criteria:
- Integration tests can locate deterministic records by story.
- No flaky test due to random IDs.

### Phase B: Backend Integration Expansion (Money + Workflow)

Goal: Add 6-8 integration tests (real DB).

Status: completed (2026-02-09)

Targets:
- [x] B1: Quote -> Order conversion (accepted -> order created)
- [x] B2: Order -> Payment -> Receivable aging updates
- [x] B3: Collection tasks dashboard payload contract
- [x] B4: Risk alerts for overdue payments
- [x] B5: Opportunity reminders for stagnant quote
- [x] B6: Analytics endpoint returns non-empty summary

Expected test count: +6 to +8

Commands:
- `backend/venv/bin/python -m pytest backend/tests/integration -q`

Exit criteria:
- Integration suite >= 7 tests
- Each test references a seed story

### Phase C: Backend E2E Gate (Full Flow)

Goal: 2-3 E2E tests (HTTP flow).

Status: completed (2026-02-09)

Targets:
- [x] C1: Auth -> create customer -> create quote -> approve -> create order
- [x] C2: Finance dashboard endpoint returns expected totals
- [x] C3: Risk dashboard endpoint returns at least 1 alert

Expected test count: +2

Commands:
- `backend/venv/bin/python -m pytest backend/tests/e2e -q`

Exit criteria:
- E2E suite >= 2 tests

### Phase D: Frontend E2E (Minimum UI Gate)

Goal: 4-6 Playwright tests for top user flows.

Status: completed (2026-02-09)

Targets:
- [x] D1: Login (or SKIP_AUTH) -> customers list renders
- [x] D2: Quotes list renders + view detail drawer
- [x] D3: Orders list renders + view detail drawer
- [x] D4: Finance dashboard renders with totals
- [x] D5: Risk page shows alerts

Expected test count: +4 to +6

Commands:
- `cd frontend && npm run test:e2e`

Exit criteria:
- Frontend E2E suite >= 4 tests

### Phase E: Coverage Stabilization

Goal: Keep coverage >= 70% while adding high-signal tests.

Status: completed (2026-02-09)

Tasks:
- [x] E1: Remove low-signal unit tests only when replaced by integration/E2E (none removed this iteration).
- [x] E2: Track coverage trend in progress page.

Commands:
- `backend/venv/bin/python -m pytest backend/tests -q`

Exit criteria:
- Coverage >= 70% on full suite

## 4) Reporting (Progress Page Updates)

When a phase completes, update:
- `/progress` page test asset table (counts, pass rate, coverage)
- `TEST_ASSET_PLAN.md` status (mark done)

## 5) Definition of Done (For the Plan)

- Integration tests >= 7
- Backend E2E tests >= 2
- Frontend E2E tests >= 4
- Coverage >= 70%
- All tests green locally

## 6) Execution Notes

- Always run seed before integration/E2E
- Avoid parallel DB usage during integration
- Keep story IDs stable
