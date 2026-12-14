# 02: Real corpus (300 Pages from Common Crawl)

## Goal
Replace the fixtures with 300 real Pages (100 es, 100 ca, 100 en) of restaurants located in Spain, and run ticket 01's phone evaluation on them.

## Scope
- Choose candidate URLs from the Web Data Commons schema.org extraction (Restaurant and related types).
- Fetch each candidate's HTML from Common Crawl using its archive file, offset and length. Store it in `data/raw/` (gitignored).
- Detect Page Language from Visible Text with `lingua`.
- Keep a Page only if its JSON-LD has exactly one place, with country Spain.
- Keep at most one Page per website, and fill quotas of 100 per Page Language.
- Commit `data/manifest.csv`, which records each Page's URL, archive file, offset, length and Page Language.
- `place-extract fetch` rebuilds `data/raw/` from the Manifest.

## Acceptance
- On a fresh clone, `fetch` then `evaluate` reproduces the same numbers.
- The Manifest has exactly 100 Pages per language, and no website appears twice.

## Edge cases
- Character encoding: the declared charset is wrong or missing, or the page is in latin-1 or windows-1252. Detect it, never crash, and keep Catalan characters (`l·l`, `ç`, `à`) intact.
- Truncated archive records, HTTP status other than 200, and redirects: skip them and log why.
- Very short pages (cookie walls, "under construction"): drop them under a minimum Visible Text length and log why.
- Spanish and Catalan confused by the language detector: drop the Page when confidence is low.
- The same restaurant on two domains (`.com` and `.cat`): dedupe by the normalised gold phone as well as by domain.
- Not enough Pages for a quota (Catalan is likely the scarcest): fail loudly with the counts, never pad with other languages.
- Network failures during fetch: retry with backoff, and be able to resume.

## Out of scope
New fields, the LLM Extractor.
