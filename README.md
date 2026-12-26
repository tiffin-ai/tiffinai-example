# invoicer

A tiny invoicing app used as the [Tiffin AI](https://github.com/tiffin-ai/tiffinai) example project.

Its history shows a review comment that kept coming back: *use `clock.now()`, not
`datetime.now()`*. That comment is now a rule in `.context/rules/use-clock.md`,
checked locally and on every pull request. A second rule,
`.context/rules/billing-function-needs-test.md`, asks for a test whenever a pull
request adds a public billing function.

**See it on a pull request:** [#1 Add refunds](https://github.com/tiffin-ai/tiffinai-example/pull/1)
repeats the clock mistake on purpose. Its **Project rules** check fails, with the
message on the exact line under *Files changed*. It is closed, and still shows the failed check and its note.

## Try it in five minutes

You need Git, and [uv](https://docs.astral.sh/uv/) for Python.

```bash
uv tool install tiffinai
git clone https://github.com/tiffin-ai/tiffinai-example
cd tiffinai-example
```

### 1. Would the rule have been noisy?

```bash
tiffinai replay use-clock
```

```text
c631b5c07  2026-11-03  Add an audit log
    app/audit.py:7: _log.append(f"{datetime.now().isoformat()} {event}")
f28753d37  2026-10-15  Add overdue reminders
    app/billing/reminders.py:7: return datetime.utcnow() > invoice.due_at
cc8ae6d2b  2026-10-06  Add due dates to invoices
    app/billing/invoices.py:12: due_at: datetime = field(default_factory=lambda: datetime.now() + timedelta(days=30))

[use-clock] would have flagged 3 of the last 10 commits (3 lines). 7 of them touched files it is about.
1 line in 1 file match today. Nobody is asked to fix those: only new lines are checked.
```

`replay` runs the rule over past commits, so you see where it would have fired
before anyone is blocked. Two of those were fixed in later commits. The third,
in `app/audit.py`, is still there: old code, which the rule leaves alone. Only
the lines a change adds are checked, so a new rule doesn't make you fix old code
first. `tiffinai replay billing-function-needs-test` does the same for the second rule.

### 2. Make the mistake

Add a refund function that asks `datetime` for the time.

```bash
git switch -c refunds
printf 'from datetime import datetime\n\n\ndef refund_time():\n    return datetime.now()\n' > app/billing/refunds.py
tiffinai check
```

In PowerShell:

```powershell
git switch -c refunds
Set-Content app/billing/refunds.py "from datetime import datetime`n`n`ndef refund_time():`n    return datetime.now()"
tiffinai check
```

`check` looks at what you added since your last commit, and finds two problems:

```text
  app/billing/refunds.py:4: [billing-function-needs-test] New billing function? Add a test for it in tests/.
  app/billing/refunds.py:5: [use-clock] Use clock.now() from app/clock.py.
Why [billing-function-needs-test]: Billing code decides what customers pay. Reviewers kept asking for a test with each new billing function.
Why [use-clock]: datetime.now() and utcnow() have no timezone, and tests can't freeze them. Reviewers kept asking for this.
2 problems to fix. Checked the new lines of 1 file compared with your last commit, with 2 rules from this folder.
```

The first is a line rule: that line is the problem. The second is a
[change rule](https://github.com/tiffin-ai/tiffinai/blob/master/docs/rules.md#rules-about-the-whole-change):
nothing on the line is wrong, but the change is missing something. It only checks
that a file under `tests/` changed too. Whether the test is any good is still up
to review.

### 3. Put it right

```bash
printf 'from app import clock\n\n\ndef refund_time():\n    return clock.now()\n' > app/billing/refunds.py
printf 'from app.billing.refunds import refund_time\n\n\ndef test_refund_time_is_utc():\n    assert refund_time().tzinfo is not None\n' > tests/test_refunds.py
tiffinai check
```

In PowerShell:

```powershell
Set-Content app/billing/refunds.py "from app import clock`n`n`ndef refund_time():`n    return clock.now()"
Set-Content tests/test_refunds.py "from app.billing.refunds import refund_time`n`n`ndef test_refund_time_is_utc():`n    assert refund_time().tzinfo is not None"
tiffinai check
```

```text
No new problems. Checked the new lines of 2 files compared with your last commit, with 2 rules from this folder.
```

On a pull request, the same check runs in
[`.github/workflows/rules.yml`](.github/workflows/rules.yml). A finding fails the
**Project rules** check, with a note on the line, as on [#1](https://github.com/tiffin-ai/tiffinai-example/pull/1).

### 4. Find the next rule in your review comments

`tiffinai mine` reads a repository's pull request review comments and drafts a rule
for each comment that keeps coming back. This project has no real review history,
so it comes with [made-up comments](examples/README.md) to try it on:

```bash
tiffinai mine --from examples/review-comments.json
```

```text
Read 10 review comments from examples/review-comments.json: 7 by maintainers, 6 about code on the line they were left on.

1. print(): 3 comments in 3 pull requests, 2026-03-02 to 2026-05-19 (#207, #204, #201)
   Reviewers said: "Same as before: `audit.record()`, not `print()`."
   Named instead: audit.record()
   Pattern: (?<![\w.])print\(   Paths: app/**/*.py
   Replay: would have flagged 0 of the last 10 commits; 0 lines match today.
2. round(): 2 comments in 2 pull requests, 2026-03-09 to 2026-05-02 (#206, #202)
   Reviewers said: "Again `round()` on money; please use `money.add_vat()`."
   Named instead: money.add_vat()
   Pattern: (?<![\w.])round\(   Paths: app/billing/**/*.py
   Replay: would have flagged 0 of the last 10 commits; 0 lines match today.
```

The reply, the bot, the one-off comment, the passer-by and the comment about a
name are left out, as [examples/README.md](examples/README.md) says they should
be. The replay finds nothing here because the comments are made up: in a real
project it shows how often the pattern would have fired.

Add `--write` to save each as a draft rule in `.context/rules/_<id>.md`, in trial
mode. A draft is not used until you read it, say why it matters, and rename it
without the `_`. In your own project, run `tiffinai mine` with the
[GitHub CLI](https://cli.github.com/) signed in.

### 5. With a coding agent (optional)

```bash
tiffinai init
```

This connects Claude Code and Codex to the project's rules, and writes their
settings into the project, so try it on a branch you can throw away. Open Claude
Code in this folder, approve the project hooks when it asks, and ask it to add a
refund function. If it writes `datetime.now()`, it is told right after the edit.
If it adds a billing function without a test, it is told before it stops. In
Codex, you see the findings at the end of each turn; Codex itself is not told.

## Clean up

Nothing was committed, so this puts it all back:

```bash
git switch main
git branch -D refunds
rm app/billing/refunds.py tests/test_refunds.py
```

In PowerShell, `Remove-Item app/billing/refunds.py, tests/test_refunds.py` for the last line.
