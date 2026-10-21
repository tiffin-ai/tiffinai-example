import csv
import io

from app.billing.invoices import Invoice


def to_csv(invoices: list[Invoice]) -> str:
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["customer", "amount", "issued_at", "due_at"])
    for inv in invoices:
        writer.writerow([inv.customer, inv.total_label(), inv.issued_at.isoformat(), inv.due_at.isoformat()])
    return out.getvalue()
