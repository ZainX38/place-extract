from place_extract.gold import GoldPhone
from place_extract.score import Outcome, accuracy, score_phone

GOLD = GoldPhone(frozenset({"+34931234567", "+34600123456"}))
TEXT = "Tel 93 123 45 67"


def test_correct_when_prediction_matches_any_gold_phone():
    assert score_phone("+34931234567", GOLD, TEXT) is Outcome.CORRECT
    assert score_phone("+34600123456", GOLD, TEXT) is Outcome.CORRECT


def test_wrong_when_prediction_differs():
    assert score_phone("+34911111111", GOLD, TEXT) is Outcome.WRONG


def test_missed_when_nothing_predicted():
    assert score_phone(None, GOLD, TEXT) is Outcome.MISSED


def test_unanswerable_when_gold_is_not_in_visible_text():
    assert score_phone("+34931234567", GOLD, "Sin teléfono") is Outcome.UNANSWERABLE


def test_no_gold_wins_over_everything():
    assert score_phone("+34931234567", GoldPhone(frozenset(), "missing"), TEXT) is Outcome.NO_GOLD


def test_accuracy_ignores_unscored_outcomes():
    outcomes = [Outcome.CORRECT, Outcome.WRONG, Outcome.MISSED, Outcome.CORRECT,
                Outcome.UNANSWERABLE, Outcome.NO_GOLD]
    assert accuracy(outcomes) == 0.5


def test_accuracy_is_none_when_nothing_was_scored():
    assert accuracy([Outcome.NO_GOLD, Outcome.UNANSWERABLE]) is None
    assert accuracy([]) is None
