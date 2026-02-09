# WS11 INTEGRATION_FINAL Evidence (2026-02-08)

## Backend Full Test Run
- Command: `backend/venv/bin/python -m pytest backend/tests -v`
- Result: 228 passed
- Coverage: 65% (target 70% not met; see Notes)

## Backend Full Test Run (Rerun 2026-02-09)
- Command: `backend/venv/bin/python -m pytest backend/tests -v --cov=backend/app --cov-report=term-missing`
- Result: 229 passed
- Coverage: 65% (target 70% not met; unchanged)

## Backend Full Test Run (Coverage Uplift 2026-02-09)
- Command: `backend/venv/bin/python -m pytest backend/tests -v --cov=backend/app --cov-report=term-missing`
- Result: 237 passed
- Coverage: 71% (target 70% met)

## Backend E2E
- Test: `backend/tests/e2e/test_full_flow.py`
- Result: PASS (covered login → customer → product → quote → order → opportunity → analytics/finance)

## Additional Integration Tests
- `backend/tests/test_quote_workflow.py`: template + approval + version + share + convert flow (PASS)
- `backend/tests/test_order_workflow_integration.py`: full order lifecycle + payments + cancel/delete (PASS)

## Frontend Checks
- Command: `cd frontend && npm run test`
- Result: PASS (6 tests)

- Command: `cd frontend && npm run lint`
- Result: PASS

- Command: `cd frontend && npm run type-check`
- Result: PASS

## Frontend E2E (Playwright)
- Command: `cd frontend && npm run test:e2e`
- Result: PASS (crm_workflow.e2e.ts)
- Notes: webServer starts FastAPI with `SKIP_AUTH=true` for admin access during E2E

## Notes / Gaps
- Unit test coverage reported by pytest-cov is **65%**, below the 70% target in WS11 Acceptance.
- Gap areas: finance/risk services, quote/order service branches, analytics service branches.
- Recommended follow-up: expand service-layer tests for finance/risk/analytics to close the coverage delta.
