# 09: Results explorer frontend

## Goal
A small web page where a visitor can see the results and inspect any Page: the Visible Text, the Gold Label, and what each Extractor said.

## Process
Design first: use the `impeccable` skill to propose layouts, and get the user's approval before building.

## Scope (to be confirmed at design time)
- Headline metrics by field and language.
- A Page browser that filters by language, field and outcome (show me every hours miss in Catalan).
- A side-by-side view of a Page with the differences highlighted.
- Reads `results/*.json`, with no backend.

## Edge cases
- Pages that are no-gold or unanswerable stay visible, with their reason.
- Long Visible Text, and accented text.
- Empty states when a filter matches nothing.
