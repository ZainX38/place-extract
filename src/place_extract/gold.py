"""Gold Labels: the correct answers, read from a Page's own schema.org JSON-LD."""

import json
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Any

from bs4 import BeautifulSoup

from place_extract.phone import normalize_phone

# schema.org types that describe a place where food is served.
PLACE_TYPES = frozenset(
    {
        "Restaurant", "FoodEstablishment", "BarOrPub", "CafeOrCoffeeShop",
        "FastFoodRestaurant", "Bakery", "Brewery", "Winery", "IceCreamShop",
        "Distillery",
    }
)


class NoGold(Exception):
    """The Page has no usable place in its JSON-LD. The message says why."""


@dataclass(frozen=True)
class GoldPhone:
    """The Gold Label for phone. Empty `values` means no gold, and `problem` says why."""

    values: frozenset[str]
    problem: str | None = None


def find_place(html: str) -> dict[str, Any]:
    """Return the single place node described by the Page's JSON-LD.

    Raises NoGold if there is no place, or more than one (e.g. a chain listing branches).
    """
    places: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for node in _json_ld_nodes(html):
        if not _is_place(node):
            continue
        node_id = node.get("@id")
        if isinstance(node_id, str):
            if node_id in seen_ids:
                continue  # The same place repeated in several blocks.
            seen_ids.add(node_id)
        places.append(node)
    if not places:
        raise NoGold("no restaurant in JSON-LD")
    if len(places) > 1:
        raise NoGold(f"{len(places)} restaurants in JSON-LD")
    return places[0]


def gold_phone(place: dict[str, Any]) -> GoldPhone:
    raw = place.get("telephone")
    if raw is None or raw == "" or raw == []:
        return GoldPhone(frozenset(), "missing")
    raws = raw if isinstance(raw, list) else [raw]
    values = frozenset(
        phone for item in raws if isinstance(item, str) if (phone := normalize_phone(item))
    )
    if not values:
        return GoldPhone(frozenset(), "unparseable")
    return GoldPhone(values)


def _json_ld_nodes(html: str) -> Iterator[dict[str, Any]]:
    soup = BeautifulSoup(html, "lxml")
    for script in soup.find_all("script"):
        if "ld+json" not in str(script.get("type", "")).lower():
            continue
        try:
            # strict=False accepts raw control characters inside strings, which is common.
            data = json.loads(script.get_text(), strict=False)
        except json.JSONDecodeError:
            continue  # One broken block must not hide valid blocks on the same Page.
        yield from _walk(data)


def _walk(data: Any) -> Iterator[dict[str, Any]]:
    if isinstance(data, list):
        for item in data:
            yield from _walk(item)
    elif isinstance(data, dict):
        yield data
        # Places can be nested anywhere: in "@graph", in a WebPage's "mainEntity", ...
        for value in data.values():
            yield from _walk(value)


def _is_place(node: dict[str, Any]) -> bool:
    types = node.get("@type", [])
    types = types if isinstance(types, list) else [types]
    # "schema:Restaurant" and "http://schema.org/Restaurant" both mean "Restaurant".
    names = {t.rsplit("/", 1)[-1].rsplit(":", 1)[-1] for t in types if isinstance(t, str)}
    return bool(names & PLACE_TYPES)
