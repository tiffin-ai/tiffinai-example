from datetime import datetime

from app.billing.invoices import Invoice


def is_overdue(invoice: Invoice) -> bool:
    return datetime.utcnow() > invoice.due_at


def reminder_text(invoice: Invoice) -> str:
    return f"Invoice for {invoice.customer} ({invoice.total_label()}) is overdue."
