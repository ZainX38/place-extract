# 01: Walking skeleton (phone, Baseline Extractor, one fixture Page)

## Goal
Run the whole pipeline once, from raw HTML to a score, for a single field. Later tickets add fields and data, not new architecture.

## Scope
- Python project set up with `uv`, `pytest` and `ruff`.
- Scrub a Page (remove JSON-LD, microdata, RDFa, meta/OpenGraph). Scrubbing raises an error if any Leak survives.
- Turn a Scrubbed Page into Visible Text, keeping headers and footers and keeping block boundaries.
- Read the Gold Label for phone from the Page's JSON-LD.
- A Baseline Extractor that finds a Spanish phone number with a regular expression.
- Score each Page as correct, wrong, missed, unanswerable or no gold.
- A command `place-extract evaluate PAGE.html...` that prints one line per Page and the overall accuracy.

## Acceptance
- `uv run pytest` passes, and `uv run place-extract evaluate tests/fixtures/pages/*.html` prints a result for every fixture.

## Edge cases
- The JSON-LD uses `@graph`, a top-level list, a list of `@type` values, or prefixed types (`schema:Restaurant`, `http://schema.org/Restaurant`).
- One JSON-LD block is invalid JSON while another is valid: skip the invalid one and keep going.
- The JSON-LD describes several places (a chain listing its branches): no gold, with the reason given.
- `telephone` is a list, is missing, or can't be parsed: an empty Gold Label with the reason given.
- The gold phone only exists in the JSON-LD: the field is unanswerable.
- A phone split across inline tags (`<b>93</b> 123 45 67`) must stay on one line of Visible Text.
- Look-alike numbers must not be read as phones: postcodes, VAT/CIF numbers (`B12345678`), digit runs longer than 9.
- Phone written as `+34931234567`, `0034 931 234 567`, `(+34) 93 123 45 67` or `931-234-567`.

## Out of scope
Fetching real Pages, other fields, the LLM Extractor.
