from datetime import datetime, timezone

from app import clock
from app.billing.invoices import Invoice


def test_invoice_uses_the_clock():
    clock.freeze(datetime(2026, 1, 1, tzinfo=timezone.utc))
    try:
        assert Invoice("ACME", 1250).issued_at.year == 2026
    finally:
        clock.unfreeze()
