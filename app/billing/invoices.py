from dataclasses import dataclass, field
from datetime import datetime, timedelta

from app import clock


@dataclass
class Invoice:
    customer: str
    amount_cents: int
    issued_at: datetime = field(default_factory=clock.now)
    due_at: datetime = field(default_factory=lambda: datetime.now() + timedelta(days=30))

    def total_label(self) -> str:
        return f"{self.amount_cents / 100:.2f} GBP"
