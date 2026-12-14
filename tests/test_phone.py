import pytest

from place_extract.phone import normalize_phone, phone_in_text

E164 = "+34931234567"


@pytest.mark.parametrize(
    "raw",
    ["931234567", "93 123 45 67", "931 23 45 67", "931-234-567", "931.234.567",
     "+34 931 234 567", "+34931234567", "0034 931 234 567", "(+34) 93 123 45 67",
     "tel:+34-931-234-567"],
)
def test_usual_spanish_formats_normalise_to_e164(raw):
    assert normalize_phone(raw) == E164


@pytest.mark.parametrize("raw", ["", "hola", "12345", "08008", "1234567890123"])
def test_invalid_numbers_are_rejected(raw):
    assert normalize_phone(raw) is None


def test_mobile_numbers_are_valid():
    assert normalize_phone("600 12 34 56") == "+34600123456"


@pytest.mark.parametrize(
    "text",
    ["Tel: 93 123 45 67", "Tel. 931.234.567", "Llama al +34931234567", "0034 931 234 567",
     "(+34) 931-234-567", "Reservas:\n931234567"],
)
def test_phone_is_found_in_text(text):
    assert phone_in_text(E164, text)


@pytest.mark.parametrize(
    "text",
    ["Tel: 93 123 45 68", "Pedido 19312345678", "Sin teléfono", ""],
)
def test_phone_is_not_found_when_absent_or_inside_longer_number(text):
    assert not phone_in_text(E164, text)
