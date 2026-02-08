"""Quote utility tests.

TRACE: GOAL-QUOT-001, US-QUOT-002, AC-QUOT-005, AC-QUOT-006
SUBPLAN: VS-QUOT-001
"""
import pytest

from app.services.quote_pdf_service import generate_quote_pdf
from app.services.quote_service import QuoteService
from app.models.quoting.models import QuoteStatus


def test_generate_quote_pdf_bytes():
    """PDF bytes should be generated and look like a PDF file."""
    pdf_bytes = generate_quote_pdf(
        {
            "quote_number": "Q-20260208-0001",
            "customer_name": "Test Customer",
            "customer_contact": "Alex Doe",
            "customer_phone": "13800000000",
            "title": "CRM Enterprise Quote",
            "valid_until": "2026-03-10",
            "subtotal": 10000,
            "discount_amount": 500,
            "tax_rate": 6,
            "tax_amount": 570,
            "total_amount": 10070,
            "items": [
                {
                    "name": "CRM Enterprise",
                    "quantity": 10,
                    "unit": "user",
                    "unit_price": 1000,
                    "total": 10000,
                }
            ],
            "terms": "Payment terms: net 30 days.",
        }
    )

    assert isinstance(pdf_bytes, (bytes, bytearray))
    assert pdf_bytes[:4] == b"%PDF"
    assert len(pdf_bytes) > 500


def test_strip_version_suffix():
    """Version suffix should be removed from quote numbers."""
    service = QuoteService(db=None)  # type: ignore[arg-type]
    assert service._strip_version_suffix("Q-20260208-0001-V2") == "Q-20260208-0001"
    assert service._strip_version_suffix("Q-20260208-0001") == "Q-20260208-0001"
    assert service._strip_version_suffix(None) is None


class _DummyDB:
    def __init__(self) -> None:
        self.flush_calls = 0
        self.commit_calls = 0

    async def flush(self) -> None:
        self.flush_calls += 1

    async def commit(self) -> None:
        self.commit_calls += 1


class _DummyQuote:
    def __init__(self, quote_id: str, quote_number: str, status: str = QuoteStatus.DRAFT.value) -> None:
        self.id = quote_id
        self.quote_number = quote_number
        self.share_token = None
        self.status = status
        self.sales_id = "sales-001"


@pytest.mark.asyncio
async def test_generate_share_token_sets_token():
    """Share token should be generated and persisted via flush/commit."""
    db = _DummyDB()
    service = QuoteService(db)
    quote = _DummyQuote("quote-001", "Q-20260208-0001")

    async def _get_quote(_: str):
        return quote

    service.get_quote = _get_quote  # type: ignore[assignment]
    token = await service.generate_share_token(quote.id)
    assert token
    assert len(token) == 24
    assert quote.share_token == token
    assert db.flush_calls == 1
    assert db.commit_calls == 1


@pytest.mark.asyncio
async def test_record_expired_share_access_marks_expired():
    """Expired share access should mark quote as expired and commit."""
    db = _DummyDB()
    service = QuoteService(db)
    quote = _DummyQuote("quote-002", "Q-20260208-0002", status=QuoteStatus.SENT.value)

    await service.record_expired_share_access(quote, "token-xyz")
    assert quote.status == QuoteStatus.EXPIRED.value
    assert db.commit_calls == 1
