import pytest
from pydantic import ValidationError

from place_extract.baseline import extract
from place_extract.schema import PlaceDetails


@pytest.mark.parametrize(
    "text",
    ["Tel: 93 123 45 67", "Telèfon 931.234.567", "+34 931 234 567", "Reservas (+34) 931-234-567",
     "0034931234567", "Tlf:931234567."],
)
def test_finds_phone_in_usual_formats(text):
    assert extract(text).phone == "+34931234567"


@pytest.mark.parametrize(
    "text",
    ["08008 Barcelona", "CIF B12345678", "Pedido 9312345678", "Ref 1931234567",
     "Abierto de 13:00 a 16:00", "Precio 19,50 €", ""],
)
def test_ignores_things_that_are_not_phones(text):
    assert extract(text).phone is None


def test_first_valid_phone_wins():
    assert extract("Tel 931234567 / Móvil 600123456").phone == "+34931234567"


def test_skips_candidates_that_are_not_valid_numbers():
    # 9 digits starting with 9 but not a valid Spanish number, then a valid one.
    assert extract("Ref 999 99 99 99. Tel 600 12 34 56").phone == "+34600123456"


def test_place_details_rejects_non_e164_and_unknown_fields():
    with pytest.raises(ValidationError):
        PlaceDetails(phone="931234567")
    with pytest.raises(ValidationError):
        PlaceDetails(phone="+34931234567", fax="+34931234568")
