import pytest

from place_extract.gold import GoldPhone, NoGold, find_place, gold_phone


def page(*blocks: str) -> str:
    scripts = "".join(f'<script type="application/ld+json">{b}</script>' for b in blocks)
    return f"<html><head>{scripts}</head><body></body></html>"


def test_single_restaurant_is_found():
    assert find_place(page('{"@type": "Restaurant", "name": "A"}'))["name"] == "A"


def test_restaurant_inside_graph_is_found():
    html = page('{"@context": "https://schema.org", "@graph": '
                '[{"@type": "WebSite"}, {"@type": "Restaurant", "name": "A"}]}')
    assert find_place(html)["name"] == "A"


def test_restaurant_as_main_entity_is_found():
    html = page('{"@type": "WebPage", "mainEntity": {"@type": "BarOrPub", "name": "A"}}')
    assert find_place(html)["name"] == "A"


def test_top_level_list_and_type_list_and_prefixed_types():
    html = page('[{"@type": "Organization"}, {"@type": ["LocalBusiness", "schema:Restaurant"], '
                '"name": "A"}]')
    assert find_place(html)["name"] == "A"
    assert find_place(page('{"@type": "http://schema.org/Restaurant", "name": "B"}'))["name"] == "B"


def test_broken_block_does_not_hide_a_valid_one():
    html = page('{"@type": "Restaurant", oops}', '{"@type": "Restaurant", "name": "A"}')
    assert find_place(html)["name"] == "A"


def test_control_characters_inside_strings_are_accepted():
    assert find_place(page('{"@type": "Restaurant", "name": "A\tB\nC"}'))["name"] == "A\tB\nC"


def test_no_restaurant_means_no_gold():
    with pytest.raises(NoGold, match="no restaurant"):
        find_place(page('{"@type": "Organization"}'))
    with pytest.raises(NoGold, match="no restaurant"):
        find_place("<html><body>no json-ld</body></html>")


def test_several_restaurants_are_ambiguous():
    html = page('{"@type": "Restaurant", "name": "A"}', '{"@type": "Restaurant", "name": "B"}')
    with pytest.raises(NoGold, match="2 restaurants"):
        find_place(html)


def test_same_restaurant_repeated_by_id_counts_once():
    block = '{"@type": "Restaurant", "@id": "https://a.example/#r", "name": "A"}'
    assert find_place(page(block, block))["name"] == "A"


def test_gold_phone_is_normalised():
    assert gold_phone({"telephone": "93 123 45 67"}) == GoldPhone(frozenset({"+34931234567"}))


def test_gold_phone_list_keeps_every_valid_number():
    gold = gold_phone({"telephone": ["931234567", "600123456", "nope", 42]})
    assert gold.values == {"+34931234567", "+34600123456"}


@pytest.mark.parametrize(
    ("place", "problem"),
    [({}, "missing"), ({"telephone": ""}, "missing"), ({"telephone": []}, "missing"),
     ({"telephone": "call us"}, "unparseable"), ({"telephone": 931234567}, "unparseable")],
)
def test_gold_phone_problems(place, problem):
    assert gold_phone(place) == GoldPhone(frozenset(), problem)
