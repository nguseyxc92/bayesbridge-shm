# HISTORICAL VERIFICATION RECORD — not the active v0.8.0 analysis\n\nThe original demo results are superseded by the v0.8.0 analysis and its current verification report.\n\n# Synthetic Bayesian fusion demonstration: validation record

Date: 2026-11-30  
Status: numerical smoke checks passed if all checks below are PASS

## Synthetic setup

- Reference scale: T1 P2, 2400 kN, 15.91 mm, 171.2 microstrain.
- Synthetic loads: 1200, 1800, 2400 kN.
- Synthetic truth: k=0.800, g=1.030.
- Assumed synthetic observation CV: deflection=3.0%, strain=3.0%.
- Random seed: 65014.
- Analyses: deflection-only, strain-only, and fused.

## Synthetic observations

| Load (kN) | Deflection (mm) | Strain (microstrain) |
|---:|---:|---:|
| 1200 | 10.21751 | 109.78023 |
| 1800 | 14.57905 | 173.31258 |
| 2400 | 19.23508 | 217.60202 |

## Posterior summaries

| Analysis | Parameter | Truth | Posterior mean | Posterior SD | 95% interval |
|---|---|---:|---:|---:|---:|
| deflection_only | effective_stiffness_scale_k | 0.8000 | 0.80825 | 0.01395 | [0.77930, 0.83417] |
| deflection_only | strain_channel_gain_g | 1.0300 | 1.00000 | 0.04997 | [0.90152, 1.09748] |
| strain_only | effective_stiffness_scale_k | 0.8000 | 0.77654 | 0.04018 | [0.69683, 0.85441] |
| strain_only | strain_channel_gain_g | 1.0300 | 1.00934 | 0.04933 | [0.91212, 1.10556] |
| fused | effective_stiffness_scale_k | 0.8000 | 0.80427 | 0.01321 | [0.77677, 0.82869] |
| fused | strain_channel_gain_g | 1.0300 | 1.04162 | 0.02260 | [0.99736, 1.08596] |

## Numerical checks

- PASS: deflection_only posterior sums to one.
- PASS: deflection_only posterior contains only finite nonnegative values.
- PASS: strain_only posterior sums to one.
- PASS: strain_only posterior contains only finite nonnegative values.
- PASS: fused posterior sums to one.
- PASS: fused posterior contains only finite nonnegative values.
- PASS: fused stiffness posterior has finite 95% interval.
- PASS: fused gain posterior has finite 95% interval.

## Interpretation boundary

These are synthetic observations and synthetic posterior distributions. They are not measured Alveo Vecchio stiffness, sensor calibration, deterioration, or reliability results. The 3% noise CV and prior on the strain-channel gain are analyst-selected assumptions. Prior sensitivity and model discrepancy remain to be tested.

Posterior summary CSV: `07_Results/Posterior_Distributions/synthetic_fusion_posterior_summary.csv`.
