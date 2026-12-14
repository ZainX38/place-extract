# 03: LLM Extractor for phone

## Goal
Add the LLM Extractor and compare it with the Baseline Extractor on phone across the real corpus, including cost per Page.

## Scope
- The LLM Extractor calls Claude Haiku 5.5 with structured output that matches the `PlaceDetails` Pydantic model.
- If the output fails validation, retry once. If it fails again, record an Extraction Failure.
- Save responses on disk, keyed by model, prompt version and Page, so reruns are free and give the same results.
- Record cost from the token counts the API reports.
- `evaluate --extractor baseline|llm`.

## Acceptance
- Both Extractors run on all 300 Pages. Phone accuracy and cost per Page are printed for each.
- The tests never call the network; they use recorded responses.

## Edge cases
- No API key: a clear error before any work starts.
- Rate limits and server errors: back off and retry. A Page that still fails is an Extraction Failure, never skipped.
- Very long Visible Text: cut it at a fixed length and record that the Page was cut.
- The model makes up a phone that isn't in the text: score it as wrong (no special handling).
- The model returns a phone in a non-E.164 format: our own phone normaliser fixes it, the same one used for gold.
- An Extraction Failure is scored as wrong on every Answerable Field.

## Out of scope
Prompt tuning beyond a first reasonable prompt.
