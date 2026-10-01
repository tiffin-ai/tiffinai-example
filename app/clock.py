"""One place to ask for the time, so it is always UTC and tests can freeze it."""
from datetime import datetime, timezone

_frozen: datetime | None = None


def now() -> datetime:
    """The current time, timezone-aware (UTC)."""
    return _frozen or datetime.now(timezone.utc)


def freeze(at: datetime) -> None:
    """Make now() return `at` until unfreeze() is called. For tests."""
    global _frozen
    _frozen = at


def unfreeze() -> None:
    global _frozen
    _frozen = None
