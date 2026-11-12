# Google Scholar completeness audit

Checked November 12, 2026 by a separate research agent, at the user's request.

The agent opened [Nathaniel Diamant's Google Scholar profile](https://scholar.google.com/citations?user=JYKeQIoAAAAJ&sortby=pubdate)
in the browser, expanded **SHOW MORE**, and read the full **Articles 1–62** list.
Direct access through the web search tool failed; browser access succeeded.
The comparison used the 34 entries in `publications.json` and the supplied
`My Library.bib`. This audit did not modify the CV, bibliography, or Scholar profile.

Completeness here means agreement with the 62 visible Scholar records, not proof
that Scholar itself contains every publication. Counts below describe this dated
snapshot, not a live assertion about the site.

## Follow-up: missing works imported

The subsequent Zotero re-export contains all five missing works listed below.
The refreshed export has 177 records, including 36 authored records; the three
existing supplemental papers bring the CV to **39 entries**. Paper links were
added for MolCLaSS and STab, workshop venue labels were normalized, and excessively
escaped accents in Nona's author list were decoded. The seven selected resume
papers and reviewed venue/authorship overrides were preserved. The optional
records and metadata questions below remain outside this update.

## Reconciliation

Every existing CV entry has a counterpart on Scholar. The remaining records are
not all additional independent publications.

| Scholar records | Count |
| --- | ---: |
| Counterparts of existing CV entries | 34 |
| Missing distinct papers / workshop paper | 5 |
| Earlier workshop versions, optional | 2 |
| Additional conference abstracts, optional | 4 |
| Software release | 1 |
| Patent application records | 3 |
| Duplicate versions, appendices, or malformed records | 13 |
| **Total visible records** | **62** |

## Five distinct works missing from the CV and Zotero export

The first four are distinct papers/preprints. The fifth is a workshop paper and
should retain that label. Adding these would bring the present publication list
to 39 entries; 62 is not the appropriate target count.

| Title | Venue / year | Primary source |
| --- | --- | --- |
| Nona: A unifying multimodal masking framework for functional genomics | bioRxiv, 2025 | [Preprint](https://www.biorxiv.org/content/10.1101/2025.11.06.687036v1.full) |
| Complex preferences for different convergent priors in discrete graph diffusion | arXiv, 2023 | [arXiv:2306.02957](https://arxiv.org/abs/2306.02957) |
| A 3D-shape similarity-based contrastive approach to molecular representation learning | arXiv, 2022 | [arXiv:2211.02130](https://arxiv.org/abs/2211.02130) |
| Conditional diffusion with less explicit guidance via model predictive control | arXiv, 2022 | [arXiv:2210.12192](https://arxiv.org/abs/2210.12192) |
| STab: Self-supervised learning for tabular data | NeurIPS workshop on Table Representation Learning, 2022 | [Workshop paper](https://table-representation-learning.github.io/assets/papers/stab_self_supervised_learning_.pdf) |

These were initially absent from both the export and CV. All five are now
included following the user's Zotero re-export; see the follow-up above.

## Optional records and CV scope

### Earlier workshop versions

- [Finetuning Generative Models to Match Feature Distributions](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:M3NEmzRMIkIC),
  ICML 2026 Workshop on Structured Probabilistic Inference & Generative Models.
  Likely the workshop predecessor of the MMD paper; do not count as an unrelated work.
- [Deep Fitness Inference for Drug Discovery with Directed Evolution](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:2osOgNQ5qMEC),
  NeurIPS 2022 Workshop on Learning Meaningful Representations of Life.
  Related to later DeepEVFI; confirm the relationship with the author before merging.

### Additional conference abstracts

These can be listed in a separate abstracts section if desired.

- [Clinical and Genetic Associations of Deep-Learning Estimated Peak Oxygen Consumption From the Resting 12-Lead Electrocardiogram](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:aqlVkmm33-oC),
  Circulation 148 Suppl. 1, A18382, 2023.
- [Electrocardiogram-Based Deep Learning to Predict Peak Oxygen Consumption During Exercise](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:8k81kl-MbHgC),
  Circulation 146 Suppl. 1, A11109, 2022.
- [Identifying High-Risk Clinical Phenogroups of Pulmonary Hypertension Through a Clustering Analysis](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:roLk4NBRz8UC),
  Circulation 144 Suppl. 1, A10389, 2021.
- [Electrocardiogram-based deep learning and clinical risk factors to predict incident atrial fibrillation](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:WF5omc3nYNoC),
  Circulation 144 Suppl. 1, A12922, 2021.

### Software and patents

- [broadinstitute/ml4h: v0.0.4](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:r0BpntZqJG4C),
  Zenodo, 2023. Suitable for a software section.
- Method and device to predict exercise peak VO₂, cardiovascular outcomes and
  future death using ECG deep learning models: [2025 US application record](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:_Qo2XoVZTnwC)
  (19/197,587) and [2024 record](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:JV2RwH3_ST0C).
  Treat as one patent family pending identifier verification.
- [Biomolecule Fitness Inference Using Machine Learning for Drug Discovery with Directed Evolution](https://scholar.google.com/citations?view_op=view_citation&user=JYKeQIoAAAAJ&citation_for_view=JYKeQIoAAAAJ:e5wmG9Sq2KIC),
  US application 19/183,041, 2025. Suitable for a patents section after verification.

## Thirteen records not to add independently

| Record group | Count |
| --- | ---: |
| Antibacterial screening: earlier bioRxiv title | 1 |
| Cell atlas: earlier bioRxiv title | 1 |
| RINGER: alternate titles | 2 |
| ECG disease profiling: earlier medRxiv | 1 |
| Patient contrastive learning: duplicate listing with only C. Stultz | 1 |
| Silhouette images: earlier medRxiv title | 1 |
| Body-fat association: earlier medRxiv, malformed 2020 citation, supplementary appendix | 3 |
| Cohort design: duplicate citation | 1 |
| Patient contrastive learning: pretraining appendix | 1 |
| Inherited fat depots: undated duplicate | 1 |

The current RINGER title already matches [arXiv v2](https://arxiv.org/abs/2305.19800).
Scholar's alternate titles do not require separate entries.

## Metadata to preserve or review

- Preserve the reviewed **NeurIPS 2026** MMD and **ICML 2026** calibration venue
  overrides. Scholar still shows arXiv metadata; it does not supersede acceptance
  evidence.
- Antibacterial screening is dated **2025 on Scholar, 2026 in the export/CV**.
  This may reflect online-first versus issue-year dating. Publisher access
  redirected to an identity service, so this audit did not settle the preferred
  bibliographic year.
- No newer verified venue was found for continuous-time diffusion; its
  [arXiv record](https://arxiv.org/abs/2402.15194) still says under review.
