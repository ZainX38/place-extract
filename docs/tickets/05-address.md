# 05: Address end to end

## Goal
Gold, Baseline (GLiNER) and LLM addresses, scored on postcode plus street similarity.

## Scope
- Gold from `PostalAddress` (`streetAddress`, `postalCode`, `addressLocality`), or from a plain-string `address`.
- Baseline: multilingual GLiNER finds address spans, and a regular expression finds the postcode.
- Match: postcodes equal, and streets similar enough after normalisation (accents, case, `C/` = `Carrer` = `Calle`, `Avda` = `Avinguda` = `Avenida`, `s/n`).
- Report postcode accuracy and street accuracy separately as well.

## Edge cases
- `address` is a plain string, not a PostalAddress.
- Missing postcode in the gold: score the street only, and flag it.
- Catalan and Spanish street names for the same street (`Carrer de Balmes` and `Calle Balmes`).
- Several addresses on the page (a sister restaurant in the footer).
- GLiNER's input-length limit: split the Visible Text into chunks that overlap.
- Floor and door details (`2º 1ª`, `local 3`) are ignored when matching.

## Out of scope
Geocoding.
