#!/usr/bin/env python3
"""Build static resume/CV publications from a Zotero Better BibTeX export.

No network access or third-party dependencies. Corrections live outside the export.
"""
import argparse
import html
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "        <!-- publications:start -->"
END = "        <!-- publications:end -->"
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()


def parse_bibtex(text):
    """Parse Zotero's braced/quoted fields, including nested and escaped braces.

    Reject unsupported BibTeX expressions rather than silently dropping metadata.
    """
    entries = []
    pos = 0
    while match := re.search(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text[pos:]):
        kind, key = match.groups()
        pos += match.end()
        entry = {"id": key, "entry_type": kind.lower()}
        while True:
            whitespace = re.match(r"[\s,]*", text[pos:])
            pos += whitespace.end()
            if text[pos:pos + 1] == "}":
                pos += 1
                break
            field = re.match(r"([\w-]+)\s*=\s*", text[pos:])
            if not field:
                raise ValueError(f"Unsupported BibTeX near {key}: {text[pos:pos + 60]!r}")
            name = field[1].lower()
            pos += field.end()
            if text[pos] in '{"':
                opening = text[pos]
                pos += 1
                start, depth = pos, 1
                while pos < len(text):
                    char = text[pos]
                    if char == "\\":
                        pos += 2
                        continue
                    if opening == "{":
                        depth += (char == "{") - (char == "}")
                    elif char == '"':
                        depth = 0
                    if depth == 0:
                        break
                    pos += 1
                if depth:
                    raise ValueError(f"Unclosed field {name} in {key}")
                value = text[start:pos]
                pos += 1
            else:
                value_match = re.match(r"[^,}\s#]+", text[pos:])
                if not value_match:
                    raise ValueError(f"Unsupported value in {key}")
                value = value_match[0]
                pos += value_match.end()
            if name in entry:
                raise ValueError(f"Duplicate field {name} in {key}")
            entry[name] = value
        entries.append(entry)
    if len(entries) != len(re.findall(r"(?m)^@", text)):
        raise ValueError("Not all BibTeX records could be parsed")
    return entries


def plain(value):
    accents = {"'": "\u0301", '`': "\u0300", '"': "\u0308", '^': "\u0302",
               '~': "\u0303", 'v': "\u030c", 'c': "\u0327", '.': "\u0307"}
    value = re.sub(r"\\+(['`\"^~vc.])\s*\{?([A-Za-z])\}?",
                   lambda m: unicodedata.normalize("NFC", m[2] + accents[m[1]]), value)
    for command, replacement in {r"\l": "ł", r"\&": "&", r"\%": "%", r"\_": "_"}.items():
        value = value.replace(command, replacement)
    value = value.replace("{", "").replace("}", "").replace("--", "–")
    if "\\" in value:
        raise ValueError(f"Unconverted LaTeX: {value}")
    return re.sub(r"\s+", " ", value).strip()


def sentence_case(title):
    # Retain acronyms; Zotero also braces entire title-case phrases, so braces
    # alone cannot determine which words should retain capitalization.
    protected = re.findall(r"\b[A-Z][A-Z0-9]+(?:s)?\b", title)
    protected += ["GraphGUIDE", "TxConformal", "SMFNet", "Bernoulli", "V̇O₂"]
    result = title.lower()
    for token in protected:
        result = re.sub(r"(?<!\w)" + re.escape(token) + r"(?!\w)",
                        lambda _: token, result, flags=re.I)
    return result[:1].upper() + result[1:]


def is_self(author):
    family, _, given = author.partition(",")
    first_names = given.strip().split()
    return family.strip().casefold() == "diamant" and bool(first_names) and first_names[0] in {"Nathaniel", "Nate"}


def identity(value):
    return re.sub(r"[\W_]+", "", value.casefold())


def authored_bibtex(source):
    """Keep only authored records in the bibliography committed with the site."""
    text = source.read_text()
    entries = parse_bibtex(text)
    starts = [match.start() for match in re.finditer(r"(?m)^@", text)] + [len(text)]
    chunks = []
    for entry, start, end in zip(entries, starts, starts[1:]):
        if any(is_self(a.replace("{", "").replace("}", ""))
               for a in entry.get("author", "").split(" and ")):
            chunks.append(text[start:end].strip())
    return "% Authored publications only; generated from the supplied Zotero export.\n\n" + "\n\n".join(chunks) + "\n"


def load_publications(source, config):
    entries = parse_bibtex(source.read_text())
    authored = [e for e in entries if any(is_self(a.replace("{", "").replace("}", ""))
                                        for a in e.get("author", "").split(" and "))]
    corrections = config["corrections"]
    publications = []
    used = set()
    for entry in authored:
        key = entry["id"]
        title = plain(entry["title"])
        # Match by key, DOI, or title, so ordinary citekey changes are harmless.
        candidates = [k for k, c in corrections.items() if k == key or
                      (c.get("match_doi") and c["match_doi"].casefold() == entry.get("doi", "").casefold()) or
                      identity(c.get("match_title", "")) == identity(title)]
        if len(candidates) > 1:
            raise ValueError(f"Ambiguous corrections for {key}: {candidates}")
        correction = corrections[candidates[0]] if candidates else {}
        if candidates:
            used.add(candidates[0])
            key = candidates[0]
        authors = [plain(a) for a in entry["author"].split(" and ")]
        venue = plain(entry.get("journal") or entry.get("booktitle") or entry.get("publisher", ""))
        venue = config["venues"].get(venue, venue)
        doi = entry.get("doi", "")
        link = ("https://arxiv.org/abs/" + entry["eprint"] if entry.get("archiveprefix", "").lower() == "arxiv"
                else entry.get("url") or ("https://doi.org/" + doi if doi else ""))
        paper = {"id": key, "title": sentence_case(title), "authors": authors,
                 "year": int(entry["year"]), "month": MONTHS.index(entry["month"]) + 1 if entry.get("month") in MONTHS else 0,
                 "venue": venue, "doi": doi, "url": link, "equal_contributors": [],
                 "source_key": entry["id"]}
        paper.update({k: v for k, v in correction.items() if not k.startswith("match_") and k != "sources"})
        publications.append(paper)
    for extra in config["supplemental"]:
        matches = [p for p in publications if identity(p["title"]) == identity(extra["title"]) or
                   (extra.get("doi") and extra["doi"].casefold() == p["doi"].casefold())]
        if len(matches) > 1:
            raise ValueError(f"Multiple imported versions of {extra['title']}; review before building")
        if matches:
            matches[0].update({k: v for k, v in extra.items() if k != "sources"})
        else:
            publications.append({"month": 0, "doi": "", "equal_contributors": [],
                                 **{k: v for k, v in extra.items() if k != "sources"}})
    identifiers = [p["id"] for p in publications]
    if len(identifiers) != len(set(identifiers)):
        raise ValueError("Duplicate publication IDs")
    seen_dois, seen_titles = set(), set()
    for paper in publications:
        doi, title = paper["doi"].casefold(), identity(paper["title"])
        if (doi and doi in seen_dois) or title in seen_titles:
            raise ValueError(f"Duplicate work: {paper['title']}")
        if doi:
            seen_dois.add(doi)
        seen_titles.add(title)
        if not paper["url"].startswith("https://"):
            raise ValueError(f"Missing HTTPS paper link: {paper['id']}")
        if paper.get("publication_kind", "paper") not in {"paper", "abstract"}:
            raise ValueError(f"Unknown publication kind: {paper['id']}")
    selected = config["selected"]
    if any(key not in identifiers for key in selected):
        raise ValueError("A selected paper is missing from the export and supplements")
    unused = set(corrections) - used
    if unused:
        raise ValueError(f"Corrections no longer match the export: {sorted(unused)}")
    return sorted(publications, key=lambda p: (-p["year"], -p["month"], p["title"].casefold())), len(entries), len(authored)


def author_html(paper):
    names = []
    for index, author in enumerate(paper["authors"]):
        family, _, given = author.partition(",")
        initials = " ".join(part[0] + "." for part in re.split(r"[\s-]+", given.strip()) if part)
        name = html.escape(f"{family}, {initials}")
        if index in paper.get("equal_contributors", []):
            name += "<sup>&dagger;</sup>"
        if is_self(author):
            name = "<b>" + name + "</b>"
        names.append(name)
    return ", ".join(names)


def render(papers, config, cv=False):
    by_id = {p["id"]: p for p in papers}
    groups = ([('Publications', [p for p in papers if p.get("publication_kind") != "abstract"]),
               ('Conference Abstracts', [p for p in papers if p.get("publication_kind") == "abstract"])]
              if cv else [('Selected Publications', [by_id[key] for key in config["selected"]])])
    lines = [START]
    for heading, group in groups:
        if not group:
            continue
        lines.append(f'        <h2 class="section">{heading}</h2>')
        if heading != "Conference Abstracts":
            lines.append('        <p><sup>&dagger;</sup> Equal contribution.</p>')
        year = None
        for paper in group:
            if cv and year != paper["year"]:
                year = paper["year"]
                lines.append(f'        <h3 class="publication-year">{year}</h3>')
            title, venue = html.escape(paper["title"]), html.escape(paper["venue"])
            link = html.escape(paper["url"], quote=True)
            authors = author_html(paper) if cv else paper.get("resume_authors", author_html(paper))
            if cv:
                lines.extend(['        <article class="publication">', f'          <h4>{title}</h4>',
                              f'          <div>{authors}</div>', f'          <div><i>{venue}</i>, {paper["year"]} &middot; <a href="{link}">Paper</a></div>',
                              '        </article>'])
            else:
                lines.extend([f'        <h2>{title}<span>{venue}, {paper["year"]}</span></h2>',
                              f'        {authors} &middot; <a href="{link}">Paper</a>',
                              f'        <ul><li>{html.escape(paper["contribution"])}</li></ul>'])
    lines.append(END)
    return "\n".join(lines)


def render_cv_content(content):
    talks = content.get("talks", [])
    if not talks:
        return ""
    lines = ['      <dd>', '        <h2 class="section">Selected Talks</h2>']
    for talk in talks:
        if not talk["url"].startswith("https://"):
            raise ValueError(f"Missing HTTPS talk link: {talk['title']}")
        details = html.escape(talk["venue"])
        if talk.get("date"):
            details += ", " + html.escape(talk["date"])
        if talk.get("copresenter"):
            details += ". With " + html.escape(talk["copresenter"]) + "."
        lines.extend(['        <article class="talk">',
                      f'          <h3>{html.escape(talk["title"])}</h3>',
                      f'          <div>{details} &middot; <a href="{html.escape(talk["url"], quote=True)}">Details</a></div>',
                      '        </article>'])
    lines.append('      </dd>')
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bib", type=Path, default=ROOT / "publications.bib")
    parser.add_argument("--check", action="store_true", help="Verify generated files without writing")
    args = parser.parse_args()
    config = json.loads((ROOT / "publication-overrides.json").read_text())
    papers, total, authored = load_publications(args.bib, config)
    index = (ROOT / "index.html").read_text()
    if index.count(START) != 1 or index.count(END) != 1:
        raise ValueError("Expected one publication marker pair in index.html")
    begin, end = index.index(START), index.index(END) + len(END)
    resume = index[:begin] + render(papers, config) + index[end:]
    cv = resume[:begin] + render(papers, config, cv=True) + resume[resume.index(END) + len(END):]
    if cv.count('      <!-- cv-only-content -->') != 1:
        raise ValueError("Expected one CV-only content marker in index.html")
    content = json.loads((ROOT / "cv-content.json").read_text())
    cv = cv.replace('      <!-- cv-only-content -->', render_cv_content(content))
    cv = cv.replace('<title>Nathaniel Diamant</title>', '<title>Nathaniel Diamant — CV</title>')
    cv = cv.replace('href="./" aria-current="page"', 'href="./"').replace('href="cv.html"', 'href="cv.html" aria-current="page"')
    outputs = {ROOT / "index.html": resume, ROOT / "cv.html": cv,
               ROOT / "publications.bib": authored_bibtex(args.bib),
               ROOT / "publications.json": json.dumps(papers, ensure_ascii=False, indent=2) + "\n"}
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise ValueError(f"Generated file is out of date: {path.name}")
        else:
            path.write_text(content)
    print(f"{total} Zotero records → {authored} authored records + {len(papers) - authored} supplements = {len(papers)} CV entries; {len(config['selected'])} selected.")


if __name__ == "__main__":
    main()
