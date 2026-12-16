# Materials of the external validation and of the revision rounds

This folder holds the code, the dated configuration files, the experimental records and the test-access logs of the external validation on the Corporación Favorita panel and of the three revision rounds of the study (3, 10 and 16 December 2026). The cleaned notebooks of the initial release are in `notebooks/` at the top of the repository; the files here are deposited as they were produced, without editing.

## Contents

| Folder | Content |
|---|---|
| `notebooks/` | Notebook 06 as executed, with all outputs. Parts A–C are the frozen evaluation on Rossmann, UCI and M5; Part D the robustness analyses; Part E the external validation on Corporación Favorita; Part F the second-round analyses; Part G the specification and reproduction of the weight update of M5 arm B and the record of the first deposit; Part H the comparison of a clean-copy run of this repository with the published results. |
| `scripts/` | `fetch_external_favorita.py`, which downloads the Corporación Favorita store panel and verifies its checksum. |
| `configs/` | Frozen configuration of ABMA (`abma_frozen.json`), experiment, preprocessing and study design files; `m5/` and `uci/` hold the frozen configurations of the weekly panels, among them arm B of M5 (`m5_frozen_b.json`); `environment/` holds the package environment. |
| `records/protocol/` | The pre-registration text and its amendment for arm B. |
| `records/data/` | Data manifest and download log with the checksums of the input files. |
| `records/m5/` | Development manifest of arm B and the manifest of the sealed evaluation of M5. |
| `access_logs/` | The access logs of the four panels with every recorded read of test outcomes: Rossmann, UCI, M5 and Corporación Favorita. Times are in UTC. |
| `clean_copy/` | Record of the clean-copy run of 16 December 2026: provenance (`run_record.json`), run log (`run_log.csv`), the 18 executed notebook parts and the repetition of the network refits (`executed_parts.zip`), the list of the compared forecast files (`forecast_files.csv`) and the frozen configuration written by the run (`abma_frozen_clean_copy.json`). |
| `tables/` | Result tables (CSV and LaTeX) of every revision run. |
| `figures/` | Figures (PNG and PDF) of every revision run. |
| `MANIFEST.csv` | Every deposited file with its path in the project, size, time of last modification (UTC) and SHA-256 hash. |

## Revision runs

| Run | Round | Role |
|---|---|---|
| `NB06_ROB_20261203T175558Z` | first | run of the first read of the Corporación Favorita test window |
| `NB06_ROB_20261203T185743Z` | first | final run (Parts D and E) |
| `NB06_ROB_20261210T072633Z` | second | working pass |
| `NB06_ROB_20261210T091013Z` | second | final run (Parts D, E and F) |
| `NB06_ROB_20261216T104521Z` | third | working pass |
| `NB06_ROB_20261216T105337Z` | third | final run (Part G) |
| `NB06_ROB_20261216T224310Z` | third | comparison of the clean-copy run with the published results (Part H) |

Tables are numbered as in the notebook (`tab6_16` to `tab6_91`), figures `fig6_5` to `fig6_12`.

## Clean-copy run

On 16 December 2026 the repository was cloned at tag `revision-2026-12-16` (commit 882905e) into an empty folder, the raw data were obtained and verified with `dataset/download_data.py`, and the six notebooks in `notebooks/` were executed for the three panels without changing a cell (18 notebook parts, 238 code cells, 14.2 h of computation on an Apple M1 Pro laptop). No cell ended with an error. Part H of the notebook compares the outputs and the regenerated forecast files with the published ones (Tables 6.86–6.91):

- UCI and M5 panels: all 9,349 values shown under the cells and all 35 figures are identical to the published notebooks; the regenerated forecast files agree with the stored files within 10^−9 (largest relative difference 2.5 × 10^−13).
- Rossmann, notebooks 01 and 02: 1,773 of 1,774 values and all 12 figures are identical.
- Rossmann, notebooks 03 and 04: the published outputs are the hyperparameter searches as they were run, on the earlier matrix of 43 features; a new execution searches on the final 54 features and gives other search tables. The selected configurations are stored in the frozen configuration and enter notebooks 05 and 06 as constants.
- Rossmann, notebooks 05 and 06: the forecasts of the 12 tree and linear agents and the selected configuration of the online layer and of every control are regenerated to numerical precision (26 of 26 settings of the frozen configuration are equal). The two network agents (MLP and ResNet), trained on the graphics processor, are not reproducible from run to run with a fixed seed; their forecasts differ by about 2% on average. Through them the RMSPE of ABMA is 0.11850 instead of 0.11847 in development and 0.10001 instead of 0.09998 in the final period; ABMA keeps the lowest RMSPE, and 26 of 27 Holm-corrected test decisions per period are unchanged.

The run was made by the authors on the computer and in the software environment of the original runs. It is a check that the public materials are complete and executable, not a replication by an independent party.

To repeat it: clone the repository, run `dataset/download_data.py`, and execute the notebooks 01–06 in order. The UCI and M5 parts of notebooks 05 and 06 read the frozen configuration written by the Rossmann part of notebook 05.

## How the files relate to the project layout

The notebook was executed in the project layout and refers to it by relative paths. `MANIFEST.csv` gives, for every file, its path in the project (column `Path in the project`) and its place in this folder (column `Deposited as`). To execute the notebook, restore these paths, obtain the raw data with `dataset/download_data.py` and `revision/scripts/fetch_external_favorita.py`, and run the notebooks 01–05 of the repository first, since notebook 06 reads the features, agents and frozen configuration that they produce. Part G needs only the stored forecast files of the M5 chain written by notebooks 05 and 06.

## Notes

- Raw data and stored forecast files are not deposited. The Rossmann and M5 data are subject to the terms of their competitions and are downloaded from their sources; the forecasts are regenerated by the notebooks.
- The notebook is identical to the executed one except for one warning message that contained a local file path, which was removed from the outputs.
- The hash of the arm B code recomputed from the notebook equals the hash recorded when arm B was frozen and the hash in the M5 access log (Table 6.80 of the notebook). The text file of the arm B amendment was last modified on 2 November 2026 at 14:18 UTC, after the sealed read of M5 (13:51 UTC), so its present hash differs from the hash recorded at the freeze.
- The executed notebook parts in `clean_copy/executed_parts.zip` are as written by the run, with the warning streams removed; they contained local file paths and are not results.
- `MANIFEST.csv` lists the 509 files of the first deposit (commit 882905e), with the rows of the notebook and of the three access logs updated to their present versions, and the 17 files added with the clean-copy record.
- The clean-copy run scored the test periods of the three panels again with unchanged settings. These replays are recorded in the access logs of Rossmann, UCI and M5 under `clean_copy_replays`; they are not new tests.
- All times in the access logs and manifests are in UTC.
