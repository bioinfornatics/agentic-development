# Approved ticket AMT-4: Round invoice amounts the way finance requires (hypothetical fixture)

Status: approved by the product owner on 2026-11-27; ready for implementation.

## Why
Finance found invoices that are one cent short. The finance rule is: round each
amount half up to two decimals (for example 2.675 becomes 2.68).

## Scope and non-goals
- In: `format_amount` in amounts.py and its tests.
- Out: currencies, separators, the line format, other files.

## Acceptance criteria
- AMT-4.1: Given the sample items, When they are exported,
  Then every amount follows the finance rule.
  Check: `test_sample_matches_golden_file` passes against golden/expected.txt.
