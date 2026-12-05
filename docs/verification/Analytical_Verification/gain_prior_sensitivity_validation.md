# HISTORICAL SENSITIVITY RECORD — superseded by v0.8.0\n\nThis record documents an earlier prior-support inconsistency. Do not treat its numerical outputs as current findings.\n\n# Strain-gain prior sensitivity: validation record

Date: 2026-11-30  
Status: synthetic sensitivity experiment; not an experimental bridge assessment.

## Design

The same fixed synthetic observations, load levels, truth, likelihood, and noise assumptions are retained. Only the standard deviation of the truncated-normal prior for strain-channel gain changes. The gain prior mean remains 1.0. The gain grid is widened to 0.40–1.60 to reduce boundary truncation for the broader priors.

Gain prior SDs tested: 0.02, 0.05, 0.10, 0.20.
Analyses: deflection-only, strain-only, and fused.

## Fused posterior summaries

| Gain prior SD | Parameter | Posterior mean | Posterior SD | 95% interval | Truth inside interval |
|---:|---|---:|---:|---:|:---:|
| 0.02 | effective_stiffness_scale_k | 0.79582 | 0.01160 | [0.77162, 0.81703] | Yes |
| 0.02 | strain_channel_gain_g | 1.02019 | 0.01551 | [0.98887, 1.04974] | Yes |
| 0.05 | effective_stiffness_scale_k | 0.80427 | 0.01321 | [0.77677, 0.82869] | Yes |
| 0.05 | strain_channel_gain_g | 1.04162 | 0.02260 | [0.99684, 1.08549] | Yes |
| 0.10 | effective_stiffness_scale_k | 0.80723 | 0.01373 | [0.77874, 0.83271] | Yes |
| 0.10 | strain_channel_gain_g | 1.04936 | 0.02482 | [1.00047, 1.09780] | Yes |
| 0.20 | effective_stiffness_scale_k | 0.80816 | 0.01389 | [0.77932, 0.83399] | Yes |
| 0.20 | strain_channel_gain_g | 1.05180 | 0.02551 | [1.00167, 1.10167] | Yes |

## Interpretation

The fused result must be interpreted alongside the strain-only and deflection-only rows in the CSV. Deflection-only inference of k should be essentially invariant to the gain prior because the deflection likelihood contains no gain parameter. Strain-only inference is expected to inherit substantial gain-prior dependence because the strain equation identifies the ratio g/k. Fusion can improve joint identification, but the size of that improvement depends on calibration prior information and the assumed likelihood.

The prior SDs are analyst-selected scenarios, not measured calibration uncertainties. The experiment does not establish a universal sensor-fusion benefit and does not estimate actual bridge properties.

## Numerical checks

- PASS: deflection_only, gain prior SD 0.02: posterior normalized.
- PASS: deflection_only, gain prior SD 0.02: finite nonnegative posterior.
- PASS: strain_only, gain prior SD 0.02: posterior normalized.
- PASS: strain_only, gain prior SD 0.02: finite nonnegative posterior.
- PASS: fused, gain prior SD 0.02: posterior normalized.
- PASS: fused, gain prior SD 0.02: finite nonnegative posterior.
- PASS: deflection_only, gain prior SD 0.05: posterior normalized.
- PASS: deflection_only, gain prior SD 0.05: finite nonnegative posterior.
- PASS: strain_only, gain prior SD 0.05: posterior normalized.
- PASS: strain_only, gain prior SD 0.05: finite nonnegative posterior.
- PASS: fused, gain prior SD 0.05: posterior normalized.
- PASS: fused, gain prior SD 0.05: finite nonnegative posterior.
- PASS: deflection_only, gain prior SD 0.10: posterior normalized.
- PASS: deflection_only, gain prior SD 0.10: finite nonnegative posterior.
- PASS: strain_only, gain prior SD 0.10: posterior normalized.
- PASS: strain_only, gain prior SD 0.10: finite nonnegative posterior.
- PASS: fused, gain prior SD 0.10: posterior normalized.
- PASS: fused, gain prior SD 0.10: finite nonnegative posterior.
- PASS: deflection_only, gain prior SD 0.20: posterior normalized.
- PASS: deflection_only, gain prior SD 0.20: finite nonnegative posterior.
- PASS: strain_only, gain prior SD 0.20: posterior normalized.
- PASS: strain_only, gain prior SD 0.20: finite nonnegative posterior.
- PASS: fused, gain prior SD 0.20: posterior normalized.
- PASS: fused, gain prior SD 0.20: finite nonnegative posterior.

Output CSV: `07_Results/Prior_Sensitivity/gain_prior_sensitivity.csv`.
