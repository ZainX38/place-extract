"""Evaluate one Page end to end: gold, scrub, Visible Text, extract, score."""

from dataclasses import dataclass

from place_extract import baseline
from place_extract.gold import GoldPhone, NoGold, find_place, gold_phone
from place_extract.page import scrub, visible_text
from place_extract.score import Outcome, score_phone


@dataclass(frozen=True)
class PageResult:
    outcome: Outcome
    predicted: str | None
    gold: GoldPhone


def evaluate_page(html: str) -> PageResult:
    """Score the Baseline Extractor's phone for one Page.

    Gold is read from the raw HTML. The Extractor only ever sees the Visible Text
    of the Scrubbed Page.
    """
    try:
        gold = gold_phone(find_place(html))
    except NoGold as no_gold:
        gold = GoldPhone(frozenset(), str(no_gold))

    text = visible_text(scrub(html))
    predicted = baseline.extract(text).phone
    return PageResult(score_phone(predicted, gold, text), predicted, gold)
