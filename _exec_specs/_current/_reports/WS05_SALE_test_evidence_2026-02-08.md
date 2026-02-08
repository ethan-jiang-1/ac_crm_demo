# WS05 SALE Test Evidence (2026-02-08)

## Test Run
- Command: `backend/venv/bin/python -m pytest backend/tests/test_opportunity.py backend/tests/test_opportunity_api.py -q`
- Result: 10 passed
- Notes: Deprecation warnings for datetime.utcnow (non-blocking)

## Coverage Snapshot (from pytest --cov=app)
Core slice modules:
- backend/app/services/opportunity_service.py: 86%
- backend/app/services/funnel_service.py: 94%
- backend/app/services/ai_prediction_service.py: 92%
- backend/app/services/reminder_service.py: 100%
- backend/app/models/opportunity.py: 97%
- backend/app/api/v1/funnel.py: 91%
- backend/app/api/v1/opportunity.py: 51% (API smoke coverage; core logic covered via services)

Overall coverage: 47% (includes unrelated modules; WS05 acceptance uses core slice coverage)

## AC Evidence Mapping
- AC-SALE-001: test_stage_advance_requires_requirements + API advance endpoint
- AC-SALE-002: test_mark_lost_records_reason + API lost endpoint
- AC-SALE-003: test_funnel_overview_metrics + API funnel overview endpoint
- AC-SALE-004: test_prediction_data_insufficient + test_prediction_data_sufficient + API predictions endpoint
- AC-SALE-005: test_reminders_overdue_and_stagnant (due_today/overdue/stagnant) + API reminders endpoint

## Demo Evidence
- Headless environment; UI screenshots/recording not captured.
- Functional evidence via API/service tests:
  - backend/tests/test_opportunity.py
  - backend/tests/test_opportunity_api.py
