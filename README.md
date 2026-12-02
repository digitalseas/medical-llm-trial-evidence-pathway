# Medical Large Language Model Trials and the Evidence Pathway from Model Use to Patient Health

Reproducibility data, operational codebooks, blinded dual-assistant validation sheets, and Python analysis scripts for:

> **Luo J, Alarifi MA, Wu M, Lu Q.** *Medical Large Language Model Trials and the Evidence Pathway from Model Use to Patient Health.* Journal of Clinical and Translational Science (Manuscript JCTS-2026-0416.R1).

## Repository Contents

- `INCLUDED_312_TRIALS_FINAL_CLASSIFICATIONS.csv`: Flat 312-trial × 33-field record-level classification matrix for all included ClinicalTrials.gov interventional trials (first submitted through August 4, 2026).
- `REVIEWED_RECORDS_312.json`: Complete record-level classification dataset with 18,383 verbatim source-text locator citations (`L-IDs`).
- `UPDATED_STATISTICS.json`: Recomputed principal portfolio, comparator, use, human-work, patient-response, event, and access-requirement statistics.
- `SENSITIVITY_306_CURRENT_DEFINITIONS.json`: Sensitivity comparison between the 312-trial cohort and the initial 306-trial retrieval across 18 principal estimates (maximum absolute difference: 0.91 percentage points).
- `VALIDATION.json`: Automated schema and logic quality-check summary.
- `codebooks/`: Frozen 33-field operational coding standards (`AGREED_CODING_STANDARD_v1.5.md`, `WORK_MEASUREMENT_STANDARD_v1.md`, `INCLUSIVE_INTERPRETATION_STANDARD_v1.md`, `ROOT_BOUNDARY_DECISIONS.md`, and `schema.py`).
- `ra_validation/`: Stage 3 independent blinded dual-assistant validation materials (`RA_INSTRUCTIONS_AND_CODEBOOK.md`, `RA1_BLINDED_CODING_SHEET.csv`, `RA2_BLINDED_CODING_SHEET.csv`, `PI_ONLY_ANSWER_KEY_AND_STRATA.json`, and `score_ra_validation.py`; 30 stratified trials × 8 primary constructs = 240 label-level judgments; inter-assistant agreement 238/240 [99.2%], construct-stratified overall κ = 0.983; human consensus reference vs. pipeline concordance 228/240 [95.0%], overall κ = 0.896).
- `scripts/`: Executable Python scripts for aggregation (`aggregate.py`) and figure generation (`build_inclusive_figures.py`).

## Data & Funding Note

This repository contains public ClinicalTrials.gov registry metadata and investigator-curated classifications with no participant-level data or protected health information. Supported in part by NIH CTSA grant UL1TR001436.
