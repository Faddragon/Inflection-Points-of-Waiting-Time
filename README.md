# Stage-Specific Inflection Points of Waiting Time and Survival in Oral Cavity Cancer

Code, tables and figures for the manuscript *Stage-Specific Inflection Points of Waiting Time and Survival in Oral Cavity Cancer* (revised version submitted to *Frontiers in Oncology*).

**Authors:** Araújo Dias F, De Cicco R, Pereira de Souza R, Briaunyz Milan T.
**Data source:** Hospital-Based Cancer Registry of the State of São Paulo (RHC/SP), coordinated by the Fundação Oncocentro de São Paulo (FOSP), 2000–2025.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Faddragon/Inflection-Points-of-Waiting-Time/blob/main/Supplementary_Notebook_Oral_Cancer_Inflection_Points_Academic.ipynb)

## What this repository contains

| Path | Content |
|---|---|
| `Supplementary_Notebook_Oral_Cancer_Inflection_Points_Academic.ipynb` | Full analysis, from the analytic dataset to every table and figure |
| `data/df_oral_analytic.xlsx` | Analytic dataset of the final cohort (n = 9,880); derived times, no identifiers, no calendar dates |
| `results/tables/` | Tables 1–3 of the manuscript (`.xlsx`) |
| `results/figures/` | Figures 1–6 of the manuscript (`.png`) |
| `export_analytic_dataset_colab_cell.py` | Helper that creates the analytic dataset from the authors' working notebook |
| `requirements.txt` | Python packages |

## Study in brief

Surgically treated patients with oral cavity squamous cell carcinoma (ICD-O-3 C02–C06) registered in the RHC/SP. Three waiting times were studied: diagnosis to specialist consultation (**ta**), consultation to treatment (**tb**) and diagnosis to treatment (**tc = ta + tb**). Outcomes are overall survival (OS) and recurrence-free survival (RFS; recurrence or death).

**Cohort.** 25,131 records → 9,880 patients after exclusion of age < 18 or > 90 years (248), inconsistent staging or treatment outside NCCN guidance (3,243), date-entry errors (3,693), non-surgical primary treatment (7,631), metastatic disease or T4b (323) and no valid time zero (113). There were 6,185 deaths and 6,483 recurrence-or-death events.

### Methods (summary)
- **Time zero is the start of treatment.** Follow-up from diagnosis would require patients to survive the waiting period to be counted (immortal-time bias).
- **Hospital-based registry.** The RHC/SP covers patients who reached accredited oncology hospitals; it is not population-based like SEER, and recurrence capture may be incomplete.
- **Cox regression** with ta and tb (per 30 days), age, sex, clinical stage, subsite and treatment modality; proportional hazards checked with the Schoenfeld test; FDR across the 26 coefficients.
- **Cutpoint search.** Maximally selected log-rank statistic over 15–180 days (at least 50 patients per group). P-values are corrected for the search by **permutation** (2,000 permutations, seed 42). Benjamini–Hochberg FDR across the **24 stage-specific searches** (3 intervals × 4 stages × 2 outcomes).
- The cutpoint search is exploratory. A shorter wait associated with worse outcome is read as **confounding by indication** (more symptomatic or aggressive disease is treated sooner), not as a benefit of longer waiting.

### Main results
- Median waits: ta 19 days [IQR 2–40], tb 36 [9–65], tc 62 [33–97].
- Overall cohort cutpoints (permutation p): OS ta 15 d (0.008), tb 75 d (0.0015), tc 83 d (0.597); RFS ta 15 d (< 0.001), tb 75 d (0.010), tc 179 d (0.939).
- Stage-specific searches: six of 24 have a permutation p < 0.05; **none** remains after FDR (minimum q = 0.1199).
- Cox: ta HR 0.93 per 30 days (0.90–0.96) for OS and 0.92 (0.89–0.95) for RFS, in the direction of confounding by indication; tb HR 1.00 for both outcomes. Stage IV vs I: HR 2.66 (2.45–2.89) for OS.

## How to reproduce

1. Open the notebook in Colab (badge above) or clone the repository and run `pip install -r requirements.txt`, then `jupyter lab`.
2. Run all cells. The dataset is read from `data/` (or from this repository when the notebook is opened from GitHub).
3. Tables and figures are written to `results/tables/` and `results/figures/`.

The permutation step uses a fixed seed (42), so results are reproducible with the same package versions. The notebook prints the versions it ran with, and checks the fast log-rank scan against `lifelines` at each overall cutpoint. The full run (about 30 searches × 2,000 permutations) takes several minutes on a standard Colab CPU.

| Manuscript item | Notebook section | Output file |
|---|---|---|
| Table 1 | 3 | `results/tables/Table_1.xlsx` |
| Table 2 | 5 | `results/tables/Table_2.xlsx` |
| Table 3 | 7 | `results/tables/Table_3.xlsx` |
| Figure 1 (equation) | 6.1 | `results/figures/Figure_1.png` |
| Figure 2 (flow diagram) | not computed in the notebook | `results/figures/Figure_2.png` |
| Figure 3 (Kaplan–Meier) | 4 | `results/figures/Figure_3.png` |
| Figure 4 (overall search) | 6.3 | `results/figures/Figure_4.png` |
| Figures 5 and 6 (stage-specific) | 7 | `results/figures/Figure_5.png`, `Figure_6.png` |

The figure and table files in `results/` are the versions used in the manuscript. Re-running the notebook regenerates them (for Figures 5 and 6 with a simpler layout, and figure numbering as in the notebook).

## Data

The analytic dataset has one row per patient and only derived variables (waiting times in days, follow-up in months, event indicators, age, sex, stage, subsite, treatment, T and N category). It contains no names, record numbers or dates. The original registry file is held by FOSP and is not distributed here.

## Limitations (see the manuscript)
Hospital-based registry; possible under-recording of recurrence; stage may mediate part of the effect of ta; confounding by indication cannot be removed with registry data; cutpoints are exploratory and none of the stage-specific cutpoints survives multiplicity correction.

## TODO before release
- [ ] Confirm the FOSP terms of use for redistributing the analytic dataset.
- [ ] Add a LICENSE file (code) and a data-use statement.
- [ ] Archive a release on Zenodo and add the DOI.
- [ ] Record the SHA-256 of `data/df_oral_analytic.xlsx`.

## Citation
Araújo Dias F, De Cicco R, Pereira de Souza R, Briaunyz Milan T. Stage-Specific Inflection Points of Waiting Time and Survival in Oral Cavity Cancer. *Frontiers in Oncology* (under revision).
