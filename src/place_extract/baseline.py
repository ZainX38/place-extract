"""Baseline Extractor: cheap rules, no model calls."""

import re

from place_extract.phone import normalize_phone
from place_extract.schema import PlaceDetails

# A Spanish number (9 digits starting 6-9) with optional +34/0034 prefix and single
# separators between digits. Must not touch letters or digits on either side, which
# rules out VAT numbers like "B12345678" and longer digit runs.
_PHONE_CANDIDATE = re.compile(
    r"(?<![\w+(])(?:\(?(?:\+|00)\s?34\)?[\s.\-]*)?[6789](?:[\s.\-]?\d){8}(?![\w])"
)


def extract(visible_text: str) -> PlaceDetails:
    return PlaceDetails(phone=_first_phone(visible_text))


def _first_phone(text: str) -> str | None:
    for match in _PHONE_CANDIDATE.finditer(text):
        if phone := normalize_phone(match.group()):
            return phone
    return None
