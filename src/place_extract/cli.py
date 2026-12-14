"""Command line: `place-extract evaluate PAGE.html...`."""

import argparse
import sys
from collections import Counter
from pathlib import Path

from bs4 import UnicodeDammit

from place_extract.pipeline import evaluate_page
from place_extract.score import Outcome, accuracy


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="place-extract")
    commands = parser.add_subparsers(dest="command", required=True)
    evaluate = commands.add_parser("evaluate", help="score phone extraction on HTML files")
    evaluate.add_argument("pages", nargs="+", type=Path)
    args = parser.parse_args(argv)
    return _evaluate(args.pages)


def _evaluate(paths: list[Path]) -> int:
    outcomes: list[Outcome] = []
    failed = 0
    for path in paths:
        try:
            # Pages come with unreliable encodings; let bs4 detect the real one.
            html = UnicodeDammit(path.read_bytes()).unicode_markup
            result = evaluate_page(html)
        except Exception as error:  # One bad Page must not stop the run.
            print(f"{path.name}\terror\t{type(error).__name__}: {error}", file=sys.stderr)
            failed += 1
            continue
        outcomes.append(result.outcome)
        gold = ",".join(sorted(result.gold.values)) or result.gold.problem
        print(f"{path.name}\t{result.outcome}\tpredicted={result.predicted}\tgold={gold}")

    counts = Counter(outcomes)
    acc = accuracy(outcomes)
    scored = counts[Outcome.CORRECT] + counts[Outcome.WRONG] + counts[Outcome.MISSED]
    acc_text = "n/a" if acc is None else f"{acc:.1%}"
    print(
        f"phone accuracy: {acc_text} ({counts[Outcome.CORRECT]}/{scored} scored; "
        f"{counts[Outcome.UNANSWERABLE]} unanswerable, {counts[Outcome.NO_GOLD]} no-gold, "
        f"{failed} errors)"
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
