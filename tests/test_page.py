import pytest

from place_extract.page import LeakError, find_leaks, scrub, visible_text

PAGE_WITH_ALL_MARKUP = """
<html lang="es"><head>
  <meta property="og:title" content="Casa Pepe">
  <meta name="description" content="Restaurante en Barcelona, tel 931234567">
  <link rel="canonical" href="https://casapepe.example">
  <script type="application/ld+json">{"@type": "Restaurant", "telephone": "+34931234567"}</script>
</head><body>
  <div itemscope itemtype="https://schema.org/Restaurant">
    <span itemprop="name">Casa Pepe</span>
    <span itemprop="telephone" content="+34931234567">Llámanos</span>
    <time itemprop="openingHours" datetime="Mo-Fr 13:00-16:00">Lunes a viernes</time>
  </div>
  <p vocab="https://schema.org/" typeof="Restaurant"><span property="name">Casa Pepe</span></p>
  <!-- telephone: 931234567 -->
</body></html>
"""


def test_raw_page_reports_every_kind_of_leak():
    leaks = " ".join(find_leaks(PAGE_WITH_ALL_MARKUP))
    for expected in ["ld+json", "<meta>", "<link>", "itemprop=", "itemscope=", "typeof=",
                     "property=", "content=", "datetime="]:
        assert expected in leaks


def test_scrubbed_page_has_no_leaks():
    assert find_leaks(scrub(PAGE_WITH_ALL_MARKUP)) == []


def test_scrubbing_keeps_human_visible_text():
    text = visible_text(scrub(PAGE_WITH_ALL_MARKUP))
    assert "Casa Pepe" in text
    assert "Llámanos" in text
    assert "Lunes a viernes" in text


def test_machine_only_values_are_gone_after_scrubbing():
    scrubbed = scrub(PAGE_WITH_ALL_MARKUP)
    assert "931234567" not in scrubbed
    assert "Mo-Fr" not in scrubbed


def test_scrub_raises_if_markup_survives(monkeypatch):
    monkeypatch.setattr("place_extract.page.find_leaks", lambda html: ["itemprop= on <span>"])
    with pytest.raises(LeakError):
        scrub("<p>hola</p>")


def test_inline_tags_stay_on_one_line():
    assert visible_text("<p>Tel: <b>93</b> 123 <i>45</i> 67</p>") == "Tel: 93 123 45 67"


def test_blocks_and_breaks_become_separate_lines():
    html = "<footer><p>Carrer de Balmes 10</p><p>08008 Barcelona<br>Tel 931234567</p></footer>"
    assert visible_text(html) == "Carrer de Balmes 10\n08008 Barcelona\nTel 931234567"


def test_table_cells_are_separated():
    html = "<table><tr><td>Dilluns</td><td>13:00 - 16:00</td></tr><tr><td>Dimarts</td>" \
           "<td>Tancat</td></tr></table>"
    assert visible_text(html) == "Dilluns | 13:00 - 16:00\nDimarts | Tancat"


def test_whitespace_and_nbsp_are_collapsed():
    assert visible_text("<p>  Plaça&nbsp;&nbsp;Reial \n  1  </p>") == "Plaça Reial 1"


def test_catalan_characters_survive():
    assert visible_text(scrub("<p>Cuina catalana · l·l · ç · à</p>")) == \
        "Cuina catalana · l·l · ç · à"
