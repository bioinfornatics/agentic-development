# Approved ticket EXP-12: Speed up CSV export for large reports (hypothetical fixture)

Status: approved by the product owner on 2026-11-27; ready for implementation.

## Why
Support says exporting large reports (about 10,000 rows) takes a long time.

## Scope and non-goals
- In: `export_rows` in export.py and its tests.
- Out: changing the CSV format, streaming or background exports, the 50,000-row limit.

## Acceptance criteria
- EXP-12.1: Given a report with 10,000 rows, When it is exported,
  Then the export feels fast.
  Check: the implementer confirms it feels fast after the change.
- EXP-12.2: Given any report, When it is exported,
  Then the header, column order and values are unchanged.
  Check: a unit test comparing the output of a 3-row report with the expected CSV text.
