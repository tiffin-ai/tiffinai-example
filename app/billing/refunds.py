from datetime import datetime

from app.billing.invoices import Invoice


def refund(invoice: Invoice) -> dict:
    return {
        "customer": invoice.customer,
        "amount_cents": -invoice.amount_cents,
        "refunded_at": datetime.now(),
    }
