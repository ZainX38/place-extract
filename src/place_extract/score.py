"""Scoring one field of one Page against its Gold Label."""

from collections import Counter
from enum import StrEnum

from place_extract.gold import GoldPhone
from place_extract.phone import phone_in_text


class Outcome(StrEnum):
    CORRECT = "correct"
    WRONG = "wrong"
    MISSED = "missed"  # Answerable, but the Extractor returned nothing.
    UNANSWERABLE = "unanswerable"  # Gold exists but is not in the Visible Text.
    NO_GOLD = "no-gold"


SCORED = (Outcome.CORRECT, Outcome.WRONG, Outcome.MISSED)


def score_phone(predicted: str | None, gold: GoldPhone, visible_text: str) -> Outcome:
    if not gold.values:
        return Outcome.NO_GOLD
    if not any(phone_in_text(value, visible_text) for value in gold.values):
        return Outcome.UNANSWERABLE
    if predicted is None:
        return Outcome.MISSED
    # Any of the Page's gold phones counts: the Page may list several.
    return Outcome.CORRECT if predicted in gold.values else Outcome.WRONG


def accuracy(outcomes: list[Outcome]) -> float | None:
    """Correct / (correct + wrong + missed). None when nothing was scorable."""
    counts = Counter(outcomes)
    scored = sum(counts[o] for o in SCORED)
    return counts[Outcome.CORRECT] / scored if scored else None
