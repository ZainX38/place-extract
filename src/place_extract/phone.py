"""Phone numbers: one normal form (E.164) shared by Gold Labels and Extractors."""

import re

import phonenumbers

# All Pages are restaurants located in Spain (docs/adr/0003).
DEFAULT_REGION = "ES"


def normalize_phone(raw: str) -> str | None:
    """Return `raw` as an E.164 string such as "+34931234567", or None if it is not valid."""
    try:
        number = phonenumbers.parse(raw, DEFAULT_REGION)
    except phonenumbers.NumberParseException:
        return None
    if not phonenumbers.is_valid_number(number):
        return None
    return phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.E164)


def phone_in_text(e164: str, text: str) -> bool:
    """True if the phone `e164` is written somewhere in `text`, in any usual format.

    Separators (spaces, dots, dashes, brackets) may appear between digits, and the
    country code is optional. The number must not be part of a longer digit run.
    """
    number = phonenumbers.parse(e164)
    sep = r"[\s.\-()]*"
    national = sep.join(phonenumbers.national_significant_number(number))
    country = sep.join(str(number.country_code))
    pattern = rf"(?<!\d)(?:\(?(?:\+|00)?{sep}{country}\)?{sep})?{national}(?!\d)"
    return re.search(pattern, text) is not None
