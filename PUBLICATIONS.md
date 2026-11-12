# Updating the resume and CV

See [README.md](README.md) for the step-by-step export, build, preview, and
troubleshooting workflow. This document records the initial reconciliation and
data-management details.

The website has two static views: `index.html` contains selected publications and
contribution statements; `cv.html` contains the full imported bibliography and
selected talks. Both work without JavaScript. Workshop papers are labeled in their
venues; conference abstracts appear in a separate CV section.

## Routine update

1. Replace `My Library.bib` with a Zotero **Better BibTeX** export. A whole-library
   export is supported: only records whose author list includes Nathaniel or Nate
   Diamant are included. The raw export is Git-ignored. This filter cannot
   establish whether an export is complete.
2. Run `python3 scripts/build_publications.py --bib "My Library.bib"` from this
   repository. This also updates the tracked authored-only `publications.bib`
   snapshot. Subsequent builds can use `python3 scripts/build_publications.py`
   without the raw export.
3. Review the generated changes, especially new titles, authors, venues, and dates.
   Preview `index.html` and `cv.html` using a local HTTP server.
4. Run `python3 scripts/build_publications.py --check` to confirm the generated
   files are current. Publication requires the normal GitHub Pages workflow.

No external Python packages or network calls are required. This is an export/import
workflow; it does not connect to a Zotero account or scrape Scholar.

## Data ownership

- `My Library.bib`: local, Git-ignored Zotero export; the build never rewrites it.
- `publications.bib`: tracked authored-only bibliography, used by default so the
  build works in a fresh checkout without the original library.
- `publication-overrides.json`: reviewed corrections, supplemental papers missing
  from the export, preferred reading links, equal-contribution author indices
  (zero-based), selected-paper order, and personal contribution statements.
- `cv-content.json`: manually maintained selected talks, dates, venues, and sources.
- `publications.json`: generated, normalized authored-publication data.
- `index.html`: hand-edited resume template, with a generated publications block
  between `publications:start` and `publications:end` comments.
- `cv.html`: generated from that template; edit common content in `index.html`.

Update contribution statements and publication details in the overrides file,
then rebuild. Keep the `sources` notes with bibliographic corrections. Accepted
venues can be recorded before proceedings exist: the MMD paper is NeurIPS 2026,
while its reading link is arXiv. A reading link does not determine venue or year.

Corrections match Zotero records by citekey, DOI, or normalized title. Supplemental
records merge with a later export when the title or DOI matches. The build stops
on duplicate works, missing links, missing selected papers, or unmatched corrections
so a problematic refresh can be reviewed before publication. If both title and DOI
change, update the matching metadata explicitly.

## Initial reconciliation (November 12, 2026)

The export contains 172 records; 31 name Diamant as an author. Three supplemental
records bring the CV to 34 entries: MMD fine-tuning, calibration to distributional
constraints, and DeepEVFI. This is the supplied export plus known missing papers,
not an independent completeness audit of Scholar.

A subsequent [Scholar audit](PUBLICATION_AUDIT.md) compared the CV with all 62
visible profile records and found five additional distinct works. The user's
subsequent re-export included all five: 177 total records, 36 authored records,
and three supplements now produce 39 CV entries. The initial counts below are
retained as a record of the first reconciliation.

Reviewed repairs include SMFNet's DOI and equal-contribution credit, TxConformal's
DOI, the missing V̇O₂ in a clinical paper title, and ICML 2024 as the venue for
Feedback efficient online fine-tuning. Journal abbreviations are expanded for
display. Existing preprint links are preserved; other entries use DOI links until
a preferred preprint is verified.

The macrocyclic-peptide ensemble preprint uses its first posting year, 2023,
rather than the export's 2024 revision date. The 2023 exercise-ECG conference
abstract and 2024 full paper remain separate, labeled entries. Other publication
metadata comes from the export and has not all been independently reverified.

Only the two previously confirmed co-first papers have equal-contribution marks;
other papers may need additional authorship annotations. More detailed CV sections
(teaching, service, patents, etc.) can be added as their content is provided.
