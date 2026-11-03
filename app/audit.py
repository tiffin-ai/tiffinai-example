from datetime import datetime

_log: list[str] = []


def record(event: str) -> None:
    _log.append(f"{datetime.now().isoformat()} {event}")


def entries() -> list[str]:
    return list(_log)
