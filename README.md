# Bayesian Bridge Monitoring Fusion

**Associated paper:** *Physics-Based Bayesian Fusion of Heterogeneous Monitoring Data for Reliability Updating of Deteriorating Concrete Bridges* (SHMII-14 Paper 650).

Reproducible research code and supporting materials for the SHMII-14 study on Bayesian fusion of synthetic strain and deflection measurements and posterior-based serviceability reliability assessment, using published Alveo Vecchio viaduct T1 response values as reference scales.

> **Scope:** The published T1 values are source-derived experimental observations. The additional observations, parameter values, measurement errors, deterioration proxy, and reliability scenarios in the Bayesian demonstration are synthetic. The results are not a reliability update or safety certification of the actual Alveo Vecchio viaduct.

## Research question

How does combining deflection and strain measurements affect the posterior uncertainty of an effective stiffness scale and a strain-channel gain, and how does that posterior uncertainty propagate into an illustrative serviceability limit-state calculation?

## Repository contents

```text
.
├── data/                 # Published-value transcription and data dictionary
├── docs/                 # Model definitions, assumptions, and verification records
├── figures/              # Figure-generation script and exported figures
├── manuscript/           # Final paper files, source, tables, and references
├── results/              # CSV outputs used by the paper and figures
├── src/                  # Bayesian, reliability, and structural-model code
├── tests/                # Automated regression and numerical tests
├── CITATION.cff
├── CONTRIBUTING.md
├── LICENSE
├── LICENSE-DATA
└── requirements.txt
```

## Quick start

Requires Python 3.10 or later. From the repository root:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python src/bayesian/run_v080_analysis.py
python figures/source/make_figures.py
python -m unittest discover -s tests -v
```

The analysis script regenerates the principal synthetic posterior, sensitivity, predictive-check, and reliability CSV outputs under `results/`. The figure script reads those outputs and writes six figures under `figures/exports/`. Run commands from the repository root.

## Main methods

- Two-parameter reduced-order response model with effective stiffness scale `k` and strain-channel gain `g`.
- Independent truncated-normal priors and a heteroscedastic Gaussian observation model.
- A 301 × 301 uniformly spaced grid in the original `k` and `g` coordinates, evaluated stably in log space and normalized as discrete probability mass.
- Deflection-only, strain-only, and fused posterior comparisons.
- Sensitivity to measurement noise, prior width, cross-channel residual correlation, and likelihood variance-inflation discrepancy.
- Direct Monte Carlo propagation of discrete posterior mass into illustrative serviceability exceedance probabilities.

See `docs/methodology/` for the mathematical specifications and `docs/verification/` for verification evidence and limitations.

## Main outputs

- `results/data_fusion/posterior_marginal_summary.csv`
- `results/posterior_predictive/posterior_predictive_checks.csv`
- `results/measurement_noise_sensitivity/noise_sensitivity_v080.csv`
- `results/prior_sensitivity/correlation_discrepancy_v080.csv`
- `results/reliability_analysis/posterior_propagated_synthetic_reliability_v080.csv`
- `figures/exports/`

## Manuscript

The final candidate PDF and editable DOCX are in `manuscript/final/`. The Markdown manuscript source, bibliography, and tables are included for traceability. The candidate is an author-prepared conference manuscript, not a publisher's final version.

## Data provenance and limitations

The file `data/published/alveo_vecchio_table10_t1.csv` transcribes selected values from Table 10 of Tonelli et al. (2023). It is included for traceability and remains subject to the source publication's rights and terms. It is not licensed by the repository's open-data license.

The Alveo Vecchio C3sx span is described in the cited source as unaffected by the 2005 landslide and without corrosion degradation. The synthetic stiffness-scale reduction is an analyst-defined scenario, not observed bridge deterioration. The reduced-order trilinear reconstruction is not a nonlinear finite-element model, and its slopes are not flexural rigidity `EI`. The serviceability limits are illustrative analytical scenarios, not governing code limits.

## Citation

Tonelli, D., Rossi, F., Brighenti, F., Verzobio, A., Bonelli, A., and Zonta, D. (2023). Prestressed concrete bridge tested to failure: the Alveo Vecchio viaduct case study. *Journal of Civil Structural Health Monitoring*, 13(4–5), 873–899. https://doi.org/10.1007/s13349-022-00633-w

Please cite the associated SHMII-14 paper when its final bibliographic details become available.

## Licensing

- Original source code: MIT License (`LICENSE`).
- Original synthetic data, documentation, and original figures: CC BY 4.0 (`LICENSE-DATA`), except where a file-level notice says otherwise.
- Third-party source-derived observations and the manuscript: excluded from those grants unless the relevant rights holders separately authorize reuse.

## Status

This repository packages the corrected v1.0.0 manuscript candidate and its reproducibility materials. It does not claim that conference submission or peer review has been completed.
