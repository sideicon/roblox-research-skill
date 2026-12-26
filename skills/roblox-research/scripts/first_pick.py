"""Prepare a standalone local First pick ballot with no recorded responses."""
import argparse
import json
from pathlib import Path
import re
import unicodedata

SOURCE = Path(__file__).resolve().parent.parent / "assets" / "First pick.html"
MARKER = '<script id="seeds" type="application/json">[]</script>'
SKIP = "None / keep scrolling"


def tidy(value):
    return " ".join(re.sub(r"[\x00-\x1f\x7f\u2028\u2029]", " ", value).split())


def normalized(value):
    return tidy(unicodedata.normalize("NFKC", value)).lower()


def render(ideas):
    if not 2 <= len(ideas) <= 5:
        raise ValueError("Supply two to five --idea pairs.")
    seen = {normalized(SKIP)}
    games = []
    for i, (name, line) in enumerate(ideas, 1):
        game = {}
        for field, raw, limit in (("title", name, 50), ("premise", line, 110)):
            value = tidy(raw)
            if not value or len(value.encode("utf-16-le")) > 2 * limit:
                raise ValueError(f"Game {i} {field} must have 1 to {limit} UTF-16 units.")
            game[field] = value
        key = normalized(game["premise"])
        if key in seen:
            raise ValueError(f"Game {i} needs a distinct premise.")
        seen.add(key)
        games.append(game)
    template = SOURCE.read_text(encoding="utf-8")
    if template.count(MARKER) != 1:
        raise ValueError("Use the original blank First pick.html from this release.")
    # Keep all user content inside an inert JSON element, including closing tags.
    data = json.dumps(games, ensure_ascii=True).replace("<", r"\u003c")
    return template.replace(MARKER, MARKER.replace("[]", data))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--idea", metavar=("TITLE", "PREMISE"), nargs=2, action="append",
                        required=True, help="Repeat for each choice. Use no more than 50 and 110 characters respectively.")
    parser.add_argument("--out", type=Path, required=True, help="An unused .html path.")
    args = parser.parse_args()
    if args.out.suffix.lower() != ".html":
        parser.error("Choose a new .html filename.")
    try:
        output = render(args.idea)
        with args.out.open("x", encoding="utf-8") as handle:
            handle.write(output)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
