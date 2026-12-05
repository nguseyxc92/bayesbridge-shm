# Cross-channel correlation and model-discrepancy sensitivity

Date: 2026-11-30  
Status: controlled synthetic likelihood sensitivity; not an experimental bridge assessment.

## Method

The fixed synthetic observations from the baseline experiment are reused. The fused likelihood is replaced by a bivariate Gaussian likelihood at each load level. The standardized residual correlation between deflection and strain is varied over rho = 0.0, 0.5, and 0.9. An additional independent model-discrepancy coefficient of variation is combined in quadrature with each channel's 3% observation-error CV. The gain prior SD remains 5%.

The discrepancy term is a deliberately simplified independent variance inflation. It is not a full stochastic-process discrepancy model and does not capture persistent bias or correlation across load stages.

## Posterior summaries

| Assumed rho | Added discrepancy CV | Parameter | Posterior mean | Posterior SD | 95% interval | Truth inside interval |
|---:|---:|---|---:|---:|---:|:---:|
| 0.0 | 0.00 | effective_stiffness_scale_k | 0.80427 | 0.01321 | [0.77636, 0.82810] | Yes |
| 0.0 | 0.00 | strain_channel_gain_g | 1.04162 | 0.02260 | [0.99591, 1.08448] | Yes |
| 0.0 | 0.02 | effective_stiffness_scale_k | 0.80352 | 0.01558 | [0.77090, 0.83198] | Yes |
| 0.0 | 0.02 | strain_channel_gain_g | 1.03870 | 0.02590 | [0.98650, 1.08809] | Yes |
| 0.0 | 0.05 | effective_stiffness_scale_k | 0.80179 | 0.02346 | [0.75381, 0.84598] | Yes |
| 0.0 | 0.05 | strain_channel_gain_g | 1.02888 | 0.03460 | [0.95992, 1.09553] | Yes |
| 0.5 | 0.00 | effective_stiffness_scale_k | 0.80560 | 0.01376 | [0.77658, 0.83074] | Yes |
| 0.5 | 0.00 | strain_channel_gain_g | 1.04561 | 0.01698 | [1.01054, 1.07734] | Yes |
| 0.5 | 0.02 | effective_stiffness_scale_k | 0.80546 | 0.01644 | [0.77121, 0.83569] | Yes |
| 0.5 | 0.02 | strain_channel_gain_g | 1.04373 | 0.01984 | [1.00324, 1.08114] | Yes |
| 0.5 | 0.05 | effective_stiffness_scale_k | 0.80572 | 0.02588 | [0.75301, 0.85463] | Yes |
| 0.5 | 0.05 | strain_channel_gain_g | 1.03628 | 0.02832 | [0.97945, 1.09058] | Yes |
| 0.9 | 0.00 | effective_stiffness_scale_k | 0.80194 | 0.01390 | [0.77263, 0.82726] | Yes |
| 0.9 | 0.00 | strain_channel_gain_g | 1.04951 | 0.00807 | [1.03191, 1.06350] | No |
| 0.9 | 0.02 | effective_stiffness_scale_k | 0.80251 | 0.01668 | [0.76787, 0.83334] | Yes |
| 0.9 | 0.02 | strain_channel_gain_g | 1.04904 | 0.00963 | [1.02829, 1.06630] | Yes |
| 0.9 | 0.05 | effective_stiffness_scale_k | 0.80560 | 0.02683 | [0.75097, 0.85616] | Yes |
| 0.9 | 0.05 | strain_channel_gain_g | 1.04671 | 0.01502 | [1.01551, 1.07458] | Yes |

## Numerical checks

- PASS: rho=0.0, discrepancy=0.00: posterior normalized.
- PASS: rho=0.0, discrepancy=0.00: finite nonnegative posterior.
- PASS: rho=0.0, discrepancy=0.02: posterior normalized.
- PASS: rho=0.0, discrepancy=0.02: finite nonnegative posterior.
- PASS: rho=0.0, discrepancy=0.05: posterior normalized.
- PASS: rho=0.0, discrepancy=0.05: finite nonnegative posterior.
- PASS: rho=0.5, discrepancy=0.00: posterior normalized.
- PASS: rho=0.5, discrepancy=0.00: finite nonnegative posterior.
- PASS: rho=0.5, discrepancy=0.02: posterior normalized.
- PASS: rho=0.5, discrepancy=0.02: finite nonnegative posterior.
- PASS: rho=0.5, discrepancy=0.05: posterior normalized.
- PASS: rho=0.5, discrepancy=0.05: finite nonnegative posterior.
- PASS: rho=0.9, discrepancy=0.00: posterior normalized.
- PASS: rho=0.9, discrepancy=0.00: finite nonnegative posterior.
- PASS: rho=0.9, discrepancy=0.02: posterior normalized.
- PASS: rho=0.9, discrepancy=0.02: finite nonnegative posterior.
- PASS: rho=0.9, discrepancy=0.05: posterior normalized.
- PASS: rho=0.9, discrepancy=0.05: finite nonnegative posterior.

## Interpretation limits

These results quantify sensitivity to assumed residual correlation and variance inflation for one fixed synthetic realization. The observations were originally generated under independent 3% channel errors and no added discrepancy. Therefore, this is a likelihood-assumption stress test, not a repeated-sampling coverage study. A high assumed correlation reduces the effective amount of independent cross-channel information. Added discrepancy generally broadens posterior distributions. Neither rho nor discrepancy CV is estimated from the published Alveo Vecchio data.

A more realistic future model should consider persistent calibration effects, load-stage correlation, temperature effects, and structured discrepancy functions. Those terms require additional monitoring data or carefully justified synthetic scenarios.

Output CSV: `07_Results/Prior_Sensitivity/correlation_discrepancy_sensitivity.csv`.
