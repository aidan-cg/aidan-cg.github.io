"""Render publications.bib into the Jekyll publications collection."""

import codecs
import json
import re
from datetime import date
from html import escape
from pathlib import Path

import latexcodec  # Registers the latex-to-Unicode codec.
from pybtex.database import parse_file

SITE_AUTHOR = "Aidan Gleich"
ROOT = Path(__file__).resolve().parents[1]
GENERATED = "<!-- Generated from publications.bib. Edit the BibTeX source. -->"


def plain(text):
    return codecs.decode(text, "ulatex").replace("{", "").replace("}", "")


def render(key, entry):
    fields = entry.fields
    year = fields["year"]
    sort_date = date.fromisoformat(fields.get("date", f"{year}-01-01"))
    venue = next(
        (plain(fields[field]) for field in ("journal", "booktitle", "institution", "publisher", "note") if fields.get(field)),
        "Preprint" if entry.type == "unpublished" else "",
    )
    authors = []
    for person in entry.persons["author"]:
        names = person.first_names + person.middle_names + person.prelast_names + person.last_names + person.lineage_names
        name = plain(" ".join(names))
        authors.append(f"<strong>{escape(name)}</strong>" if name == SITE_AUTHOR else escape(name))
    author_list = ", ".join(authors)
    citation_venue = f"{escape(venue)} ({escape(year)})" if venue else escape(year)
    metadata = {
        "title": plain(fields["title"]),
        "collection": "publications",
        "category": fields.get("category", "other"),
        "permalink": f"/publications/{key}/",
        "date": sort_date.isoformat(),
        "year": year,
        "venue": venue,
        "authors_html": author_list,
        "citation": f"{author_list}. <em>{citation_venue}</em>.",
        "selected": fields.get("selected", "").lower() == "true",
    }
    if fields.get("url"):
        metadata["paperurl"] = fields["url"]
    front_matter = "\n".join(
        f"{field}: {json.dumps(value, ensure_ascii=False)}"
        for field, value in metadata.items()
    )
    return f"---\n{front_matter}\n---\n{GENERATED}\n"


def main():
    entries = parse_file(str(ROOT / "publications.bib"), bib_format="bibtex").entries
    destination = ROOT / "_publications"
    outputs = {}
    for key, entry in entries.items():
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", key):
            raise ValueError(f"Use letters, numbers, underscores or hyphens in publication keys: {key}")
        outputs[destination / f"{key}.md"] = render(key, entry)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
    for path in sorted(destination.glob("*.md")):
        if path not in outputs and GENERATED in path.read_text(encoding="utf-8"):
            print(f"Review obsolete generated page: {path.relative_to(ROOT)}")
    print(f"Generated {len(outputs)} publication pages.")


if __name__ == "__main__":
    main()
