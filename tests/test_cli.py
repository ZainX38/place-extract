from pathlib import Path

from place_extract.cli import main

PAGES = Path(__file__).parent / "fixtures" / "pages"


def run(capsys, *paths: Path) -> tuple[int, str, str]:
    code = main(["evaluate", *map(str, paths)])
    out, err = capsys.readouterr()
    return code, out, err


def test_each_fixture_gets_its_expected_outcome(capsys):
    code, out, _ = run(capsys, *sorted(PAGES.glob("*.html")))
    lines = dict(line.split("\t")[:2] for line in out.splitlines() if "\t" in line)
    assert code == 0
    assert lines == {
        "ca_unanswerable.html": "unanswerable",
        "en_wrong_first_phone.html": "wrong",
        "es_chain_no_gold.html": "no-gold",
        "es_correct.html": "correct",
    }
    assert "phone accuracy: 50.0% (1/2 scored; 1 unanswerable, 1 no-gold, 0 errors)" in out


def test_latin1_page_is_decoded(capsys, tmp_path):
    page = tmp_path / "latin1.html"
    html = (PAGES / "es_correct.html").read_text(encoding="utf-8").replace('charset="utf-8"', "")
    page.write_bytes(html.encode("latin-1"))
    _, out, _ = run(capsys, page)
    assert "latin1.html\tcorrect" in out


def test_unreadable_page_is_reported_and_run_continues(capsys, tmp_path):
    code, out, err = run(capsys, tmp_path / "missing.html", PAGES / "es_correct.html")
    assert code == 1
    assert "missing.html\terror" in err
    assert "es_correct.html\tcorrect" in out


def test_no_scorable_pages_shows_na(capsys):
    _, out, _ = run(capsys, PAGES / "es_chain_no_gold.html")
    assert "phone accuracy: n/a" in out
