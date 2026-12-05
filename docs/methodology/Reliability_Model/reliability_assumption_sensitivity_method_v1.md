# HISTORICAL METHOD NOTE — earlier reliability sensitivity study, superseded by v0.8.0\n\nRetained for provenance only. Current reliability assumptions and results are specified in `reliability_formulation_v080.md` and `07_Results/Reliability_Analysis/posterior_propagated_synthetic_reliability_v080.csv`. Do not treat its older numerical scenarios as current findings.\n\n# Reliability assumption sensitivity method v1

## Purpose
Quantify how illustrative operational-load variability and multiplicative model discrepancy affect the synthetic serviceability-limit-state (SLS) calculation. This is a robustness study of the surrogate model, not an assessment of Alveo Vecchio.

## Response model

\[
\delta_{max}=\delta_{ref}\,Q\,D/K
\]

where `delta_ref = 15.91 mm` is the published T1 P2 temperature-compensated response used only as a response-scale anchor; `Q` is a synthetic positive operational-load multiplier with mean 1.15; `D` is a synthetic positive model-discrepancy multiplier with mean 1.0; and `K` is the dimensionless stiffness scale sampled from the previously defined prior or synthetic posterior summaries.

`Q` and `D` are lognormal. Their coefficients of variation are varied over 0.10, 0.20, 0.30 and 0.00, 0.05, 0.10 respectively. The analysis considers L/800 and L/1000 illustrative deflection thresholds for a 32.5 m span. Neither threshold is asserted to be an applicable code requirement for the actual bridge.

## Sampling and comparison

The experiment uses 500,000 Monte Carlo samples per scenario. Common standard-normal variates are reused across inference methods and sensitivity scenarios to reduce Monte Carlo noise in comparisons. The output reports the estimated exceedance probability, its binomial Monte Carlo standard error, and an equivalent standard-normal reliability index when the estimate is strictly between zero and one.

## Interpretation limits

The model is deliberately reduced-order. It does not represent Eurocode LM1 axle geometry, lane placement, dynamic amplification, structural load distribution, prestress, resistance, or a calibrated bridge finite-element model. The stiffness posterior summaries are synthetic outputs from the preceding observation-model experiment. Therefore, probabilities and reliability indices must be described as synthetic scenario results only. They must not be presented as the bridge's actual probability of failure or safety level.
