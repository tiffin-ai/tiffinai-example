---
id: billing-function-needs-test
description: A new public billing function comes with a test
paths: ["app/billing/**"]
why: Billing code decides what customers pay. Reviewers kept asking for a test with each new billing function.
enforce:
  kind: change
  pattern: '^def [a-z]'
  require: ["tests/**"]
  message: New billing function? Add a test for it in tests/.
---
When a pull request adds a public function under `app/billing/`, it also adds or changes a test in `tests/`.
Tiffin AI checks that a test file changed, not that the test is any good: that is still for review.
