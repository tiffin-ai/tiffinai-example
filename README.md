# invoicer

A tiny invoicing app used as the [Tiffin AI](https://github.com/tiffin-ai/tiffinai) example project.

Its history shows a review comment that kept coming back: *use `clock.now()`, not
`datetime.now()`*. The last commit turns that comment into a rule in
`.context/rules/use-clock.md`, checked locally and on every pull request.

**See it on a pull request:** [#1 Add refunds](https://github.com/tiffin-ai/tiffinai-example/pull/1)
repeats the mistake on purpose. Its **Project rules** check fails, with the
message on the exact line under *Files changed*. It stays open as a demo.

## Try it

```bash
uv tool install tiffinboxai==0.5.0

# Where would the rule have fired in the past?
tiffinai replay use-clock

# Break it on purpose, then check your change
git switch -c refunds
printf 'from datetime import datetime\n\n\ndef refund_time():\n    return datetime.now()\n' > app/billing/refunds.py
tiffinai check --base main
```

`app/audit.py` still calls `datetime.now()`. Tiffin AI checks only the lines a
change adds, so a new rule doesn't make you fix old code first.
