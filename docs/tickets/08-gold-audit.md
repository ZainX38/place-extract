# 08: Gold Audit

## Goal
Measure how trustworthy the Gold Labels are by checking 50 Pages by hand.

## Scope
- `place-extract audit` picks a seeded sample of 50 Pages, stratified by Page Language.
- For each field it shows the Gold Label next to the matching snippet of Visible Text, and records a verdict (correct / wrong / unsure) in `results/audit.csv`.
- The report includes the audit accuracy for each field.

## Edge cases
- The audit can be stopped and resumed partway through.
- "Unsure" verdicts are reported separately, not counted as correct.
