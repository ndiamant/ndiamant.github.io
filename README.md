# Nathaniel Diamant — resume and CV

Source for [nathanieldiamant.com](https://nathanieldiamant.com), a static site hosted
with GitHub Pages. The **Resume** view contains selected publications and personal
contribution statements. The **CV** view lists all imported authored publications,
grouped by year, with links and the author's name in bold.

## Publication workflow

```text
Zotero Better BibTeX export + reviewed overrides
                         ↓
             scripts/build_publications.py
                         ↓
     publications.json + index.html + cv.html
```

The import runs locally using Python 3 and its standard library. There is no live
Zotero connection or automatic Scholar scraping. The site serves generated HTML,
so visitors do not need access to Zotero or the bibliography file.

### Update from Zotero

1. Add new publications or correct existing records in Zotero.
2. Export the library or a publication collection as **Better BibTeX**, replacing
   the local `My Library.bib` file in the repository. This raw export is ignored
   by Git. A whole-library export is supported: the
   importer includes only records with **Nathaniel Diamant** or **Nate Diamant**
   in the author list, including middle-name and middle-initial variants.
3. Regenerate the publication data and both views:

   ```sh
   python3 scripts/build_publications.py --bib "My Library.bib"
   ```

4. Review the changes to `publications.bib`, `publications.json`, `index.html`, and `cv.html`. Check
   titles, authors, publication years, venues, and links. The author filter cannot
   detect publications absent from the export.
5. Verify the generated files and run the import checks:

   ```sh
   python3 scripts/build_publications.py --check
   python3 scripts/test_build_publications.py
   git diff --check
   ```

For an export with a different filename, use
`python3 scripts/build_publications.py --bib "path/to/export.bib"`.
The build saves only authored records in the tracked `publications.bib` snapshot.
Keep a full-library export outside the commit. To rebuild from the committed
snapshot without a fresh export, run `python3 scripts/build_publications.py`.

### Preview locally

From the repository root:

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Open [the resume](http://127.0.0.1:8765/) or
[the CV](http://127.0.0.1:8765/cv.html). The navigation switches between the two.
Browser printing uses the site's print styles and hides the navigation. Stop the
server with Ctrl-C when finished.

Generating files does not publish them. Review and commit the relevant source
and generated changes, then push through the repository's GitHub Pages workflow.

## Which file should I edit?

| File | Purpose |
| --- | --- |
| `My Library.bib` | Local, Git-ignored Zotero export. Replaced on the next export; never rewritten by the build. |
| `publications.bib` | Tracked authored-publications-only snapshot; the default build input. Updated when importing an export with `--bib`. |
| `publication-overrides.json` | Persistent bibliographic corrections, missing papers, links, authorship annotations, selection order, and contribution statements. |
| `cv-content.json` | Selected Talks and their dates, venues, copresenters, and verification links; shown only in the CV. |
| `publications.json` | Generated publication dataset; inspect it, but make corrections upstream. |
| `index.html` | Shared layout, education, experience, skills, and styles. Its marked publications block is generated. |
| `cv.html` | Generated CV view. Edit shared content in `index.html`, then rebuild. |
| `scripts/build_publications.py` | Import, normalization, validation, and HTML generation. |
| `scripts/test_build_publications.py` | Import integrity and correction-preservation tests. |

### Keep newer details than Zotero has

Use `publication-overrides.json` instead of editing the export. For example, an
accepted paper can list **NeurIPS, 2026** before proceedings exist, while linking
to its arXiv preprint. Venue, year, and reading link are independent fields; no
proceedings DOI, volume, or pages need to be invented.

The configuration has four sections:

- **`selected`**: publication IDs in resume display order. Adding a new selected
  paper also requires a `contribution` statement.
- **`venues`**: mappings from imported venue names to consistent display names.
- **`corrections`**: changes to records present in Zotero. Matching uses the
  citekey, `match_doi`, or normalized `match_title`.
- **`supplemental`**: complete records for authored papers missing from the export.
  A later export containing the same title or DOI merges with the supplement.

Useful per-paper fields include `title`, `venue`, `year`, `url`, `doi`,
`equal_contributors`, `contribution`, and `sources`. Prefer a verified preprint URL
for `url`; a journal DOI can still identify the published work. Keep source links
or verification notes with manually reviewed corrections.

`equal_contributors` is a list of **zero-based author positions**: `[0, 1]` puts
daggers on the first two authors in the full CV. A selected paper can also have
`resume_authors`, an abbreviated HTML author line; keep its daggers consistent
with the full author list. `contribution` appears only in the resume.

Set `publication_kind` to `"abstract"` in a paper's correction to place it in the
CV's separate **Conference Abstracts** section. Records without that setting
remain in **Publications**, including journal articles, conference/workshop papers,
and preprints. The resume selection remains controlled by `selected`.

Edit `cv-content.json` to update **Selected Talks**. Each talk has `title`, `venue`,
`url`, an optional `date`, and an optional `copresenter`; keep verification links
in `sources`. List talks in the desired display order. Rebuild to update the CV;
talks are not added to the resume or publication count.

Update the shared footer's date in `index.html` when appropriate and rebuild.
Do not hand-edit content between `publications:start` and `publications:end`:
the next build replaces that block.

## Resolving an import error

The build stops for duplicate works, missing HTTPS paper links, missing selected
papers, unmatched corrections, or unsupported BibTeX/LaTeX syntax. Review the
record and its override rather than removing the validation.

- **Duplicate work:** decide whether records represent the same paper or distinct
  publications. Prefer one record per work; label workshops and abstracts explicitly.
- **Unmatched correction:** check whether Zotero changed both the title and DOI,
  whether a citekey changed, or whether the new export omitted the paper. Update
  matching fields or restore the record as appropriate.
- **Missing link:** supply a verified `url` in the correction or Zotero record.
- **Out-of-date generated file:** run the build again after editing source data
  or the shared template.

See [PUBLICATIONS.md](PUBLICATIONS.md) for the initial reconciliation, known
metadata repairs, and the limits of the imported bibliography. Importing an
export is not itself a completeness audit of Google Scholar.

The [November 12, 2026 Scholar audit](PUBLICATION_AUDIT.md) reconciles all 62 visible
profile records with the CV and separates duplicate versions, abstracts, software,
and patents. Its five missing distinct works were included after a subsequent
Zotero re-export, bringing the CV to 39 entries.
