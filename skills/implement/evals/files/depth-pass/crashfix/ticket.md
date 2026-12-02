# Approved ticket EXPORT-3: Export reports that have no title (hypothetical fixture)

Status: approved by the product owner on 2026-11-27; ready for implementation.

## Why
Some customers cannot export reports they left untitled; the export crashes.
The production crash log is in crash.log.

## Scope and non-goals
- In: `export_report` in export.py and its tests, for reports without a title.
- Out: other report fields, the CSV content format, monitoring.

## Acceptance criteria
- EXPORT-3.1: Given a report whose title is missing, When it is exported,
  Then the export succeeds and the file is named `untitled.csv`.
  Check: a unit test exporting a report with `"title": None`.
