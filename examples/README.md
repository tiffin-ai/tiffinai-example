# Synthetic review comments

`review-comments.json` is **made up**. This project has no real history of review
comments, so these show what `tiffinai mine` does with some. They are in the shape
GitHub's API returns review comments (`gh api repos/OWNER/NAME/pulls/comments`).
The pull request numbers (#201 to #208) and the people (`example-reviewer-1`,
`example-reviewer-2` and others) don't exist. Nothing here is real feedback or
real use of Tiffin AI.

What is in it:

| Comments | What `mine` should do |
| --- | --- |
| "Don't `print()` in app code; use `audit.record()`", in #201, #204 and #207 | A finding: came back in three pull requests |
| "Don't `round()` money: amounts are integer cents", in #202 and #206 | A finding: came back in two pull requests |
| A comment about `writer.writerow()`, in #203 only | Nothing: only once |
| A reply ("Fixed, thanks.") | Left out: replies don't count |
| A comment from a bot | Left out: bots don't count |
| A `print()` nit from someone who reviewed one pull request | Left out: not a reviewer here |
| "Could this be called `export_invoices`?" | Nothing: it names no code on the line it was left on, so no pattern can check it |

Try it from the top of the project:

```bash
tiffinai mine --from examples/review-comments.json
tiffinai mine --from examples/review-comments.json --write   # drafts in .context/rules/_<id>.md
```

Drafts start with `_` and in trial mode. They are not used until you read them,
write the `why`, and rename the file without the `_`.
