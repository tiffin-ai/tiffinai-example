---
id: use-clock
description: Get the current time from app.clock
paths: ["app/**"]
why: datetime.now() and utcnow() have no timezone, and tests can't freeze them. Reviewers kept asking for this.
enforce:
  kind: grep
  pattern: 'datetime\.(now|utcnow)\(\)'
  message: Use clock.now() from app/clock.py.
---
Ask `app.clock.now()` for the current time. It is timezone-aware (UTC), and tests can freeze it with `clock.freeze()`.
