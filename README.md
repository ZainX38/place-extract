# PlaceExtract

Extracts structured restaurant details (address, phone, opening hours, cuisine) from web pages in Spanish, Catalan and English, and compares a cheap rule-based extractor with an LLM.

Its evaluation set needs no hand labelling. Each page's own schema.org JSON-LD is the answer key, and it is removed from the page before extraction. See [GLOSSARY.md](GLOSSARY.md) for terms, [docs/adr/](docs/adr/) for key decisions and [docs/tickets/](docs/tickets/) for the plan.

## Setup

```sh
uv sync
uv run pytest
uv run place-extract evaluate tests/fixtures/pages/*.html
```
