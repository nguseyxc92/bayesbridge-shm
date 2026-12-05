# HISTORICAL MODEL DOCUMENT — superseded by v0.8.0\n\nRetained for provenance. For active priors, likelihood, posterior and predictive model use `bayesian_model_specification_v080.md`. Outputs from the older demo are not current results.\n\n# Bayesian observation model v1.0

Date: 2026-11-30  
Status: controlled synthetic experiment specification, not an experimental calibration

## 1. Purpose

This model tests whether combining midspan deflection and bottom-midspan concrete strain can improve inference of an effective stiffness scale when the strain channel also has an uncertain multiplicative calibration factor.

The published Alveo Vecchio measurements provide response scales. The Bayesian experiment itself uses explicitly synthetic observations. No posterior from this model is an estimate of the actual Alveo Vecchio bridge condition.

## 2. Published reference values

The reference scales are taken from the temperature-compensated T1 values at P2 in Tonelli et al. (2023), Table 10:

- Total applied load: 2400 kN.
- Midspan deflection magnitude: 15.91 mm.
- Bottom-midspan concrete strain: 171.2 microstrain.

The corresponding reference coefficients are

\[
a_\delta = 15.91/2400 = 0.00662917\;\mathrm{mm/kN},
\]

\[
a_\varepsilon = 171.2/2400 = 0.0713333\;\mathrm{microstrain/kN}.
\]

These are response-scale coefficients at one published load phase. They are not independently validated structural influence coefficients and must not be used to infer EI.

## 3. Forward observation equations

For synthetic load level \(P_j\), define

\[
\mu_{\delta,j}(k)=a_\delta P_j/k,
\]

\[
\mu_{\varepsilon,j}(k,g)=a_\varepsilon P_j g/k,
\]

where:

- \(k\) is a dimensionless effective stiffness scale relative to the P2 reference. Values below one represent a lower effective stiffness in this synthetic model.
- \(g\) is a dimensionless strain-channel gain factor. It represents combined sensor calibration and strain-model scale uncertainty. It is not a measured sensor calibration value.

The observation errors are modeled as conditionally independent Gaussian errors within each channel:

\[
y_{\delta,j}\mid k \sim \mathcal N(\mu_{\delta,j}(k),\,[c_\delta\mu_{\delta,j}(k)]^2),
\]

\[
y_{\varepsilon,j}\mid k,g \sim \mathcal N(\mu_{\varepsilon,j}(k,g),\,[c_\varepsilon\mu_{\varepsilon,j}(k,g)]^2).
\]

The demonstration uses \(c_\delta=c_\varepsilon=0.03\). This 3% coefficient of variation is an analyst-selected synthetic scenario, not an estimate from the published paper.

## 4. Priors

The demonstration uses independent truncated normal priors:

\[
k\sim\mathcal N(1.0,0.25^2),\quad 0.4\leq k\leq1.6,
\]

\[
g\sim\mathcal N(1.0,0.05^2),\quad 0.8\leq g\leq1.2.
\]

The relatively informative prior on \(g\) is intentional. It represents an independently characterized sensor/model scale. A sensitivity study must later widen this prior to show how strongly the fusion result depends on calibration knowledge.

## 5. Synthetic experiment

The reference loads for the demonstration are 1200, 1800, and 2400 kN. The synthetic truth is \(k=0.80\), \(g=1.03\). Synthetic observations are generated with a fixed random seed and the stated 3% noise model.

These synthetic load levels and generated observations are not presented as additional Alveo Vecchio test data. The P1 and P2 published observations are not pooled with the synthetic observations in the likelihood.

## 6. Bayesian comparisons

Three posterior analyses are performed using the same synthetic realization and priors:

1. Deflection only: likelihood contains the deflection observations.
2. Strain only: likelihood contains the strain observations.
3. Fused: likelihood contains both channels.

The posterior is evaluated on a two-dimensional grid over \((k,g)\). The reported summaries include posterior means, standard deviations, and equal-tail 95% credible intervals for \(k\) and \(g\).

Expected identifiability behavior:

- Deflection responds to \(k\) and is independent of \(g\), so it can identify \(k\) in this simplified model.
- Strain responds to the ratio \(g/k\), so strain alone cannot cleanly distinguish stiffness change from gain change. Its inference depends strongly on the prior for \(g\).
- The fused likelihood combines the stiffness-sensitive deflection channel with the gain-sensitive strain channel. It should reduce uncertainty in the joint parameter estimates when the assumed observation model and noise levels are appropriate.

This is a deliberately small identifiability experiment. It does not yet include correlated sensor errors, model discrepancy, temperature effects, bearing compliance, nonlinear cracking, or a structural resistance limit state.

## 7. Interpretation limits and next requirements

- Do not report \(k\) as measured bridge stiffness or as a deterioration percentage for Alveo Vecchio.
- Do not interpret the selected 3% noise level or the prior on \(g\) as experimentally estimated quantities.
- Do not treat the synthetic result as validation against the full-scale test.
- Next model iteration must test prior sensitivity, correlated errors, and additive model discrepancy.
- A reliability calculation requires a separately justified limit-state model and resistance/load uncertainty. It is not included in this observation-model version.

## 8. Reproducibility

Run from the repository root:

```bash
python 05_Source_Code/Bayesian_Inference/synthetic_fusion_demo.py
```

The script writes its posterior summary to `07_Results/Posterior_Distributions/synthetic_fusion_posterior_summary.csv` and a run record to `06_Verification_Validation/Analytical_Verification/synthetic_fusion_demo_validation.md`.
