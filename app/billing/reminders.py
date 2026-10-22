from app import clock
from app.billing.invoices import Invoice


def is_overdue(invoice: Invoice) -> bool:
    return clock.now() > invoice.due_at


def reminder_text(invoice: Invoice) -> str:
    return f"Invoice for {invoice.customer} ({invoice.total_label()}) is overdue."
