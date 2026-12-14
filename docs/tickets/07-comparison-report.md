# 07: Comparison report

## Goal
A single report that compares both Extractors on every field, broken down by Page Language, with cost.

## Scope
- `place-extract report` writes `results/report.json` and `results/report.md`.
- For each field, Extractor and language: correct, wrong, missed, accuracy, and counts of unanswerable and no-gold fields with reasons.
- Cost per Page for each Extractor, and the rate of Extraction Failures.
- Confidence intervals (bootstrap) on the accuracies. With about 100 Pages per language, differences of a few points mean nothing.

## Edge cases
- A field with no scorable Pages in a language: show "n/a", never 0%.
- Results produced with different prompt versions or Manifests must not be mixed: the report records which ones it used.
