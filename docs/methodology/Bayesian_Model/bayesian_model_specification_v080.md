# Bayesian model specification v0.8.0

**Status:** controlled synthetic inference experiment. Published Alveo Vecchio measurements are used only as response-scale anchors. No synthetic observation is an additional bridge measurement.

## Parameters and priors

\(\theta=(k,g)\). The dimensionless effective stiffness scale \(k\) controls the response amplitude, while \(g\) is the multiplicative strain-channel gain. Independent priors are

\[
k\sim TN_{[0.4,1.6]}(1,0.25^2),\quad
g\sim TN_{[0.8,1.2]}(1,0.05^2).
\]

Here \(TN_{[a,b]}\) denotes a normal density truncated and normalized on [a,b]. These are analyst-specified prior assumptions, not bridge-derived probability distributions.

## Forward model and observations

The published T1 P2 temperature-compensated values are \(P_0=2400\) kN, \(\delta_0=15.91\) mm and \(\epsilon_0=171.2\) microstrain. Define \(a_\delta=\delta_0/P_0\) and \(a_\epsilon=\epsilon_0/P_0\). For synthetic load \(P_j\),

\[
\mu_{\delta,j}=a_\delta P_j/k,\qquad
\mu_{\epsilon,j}=a_\epsilon P_jg/k.
\]

Synthetic data are generated at \(P=(1200,1800,2400)\) kN, \(k=0.80\), \(g=1.03\), 3% CV in each channel, seed 65014.

For baseline inference, conditional measurement errors are Gaussian and independent across channels and load levels, with \(\sigma_{\delta,j}=c_\delta\mu_{\delta,j}\), \(\sigma_{\epsilon,j}=c_\epsilon\mu_{\epsilon,j}\), \(c_\delta=c_\epsilon=0.03\). The likelihood includes the parameter-dependent Gaussian normalization terms.

For sensitivity cases, independent multiplicative model discrepancy is represented as additional variance:
\[
s_\delta^2=(c_\delta\mu_\delta)^2+(c_m\mu_\delta)^2,\quad
s_\epsilon^2=(c_\epsilon\mu_\epsilon)^2+(c_m\mu_\epsilon)^2.
\]
For fused observations, an assumed cross-channel residual correlation \(\rho\) defines a bivariate normal likelihood with the corresponding covariance matrix. No correlation is estimated from the published bridge measurements.

## Posterior and numerical method

\[
p(k,g\mid y)\propto p(k)p(g)\prod_j p(y_{\delta,j},y_{\epsilon,j}\mid k,g)
\]
with channel terms omitted for single-channel analyses. The implementation evaluates a 301 by 301 regular grid and normalizes log posterior masses using log-sum-exp. Equal grid spacing makes the common cell area cancel in normalization. Posterior means, standard deviations and quantiles are computed from the discrete marginal masses. No Gaussian approximation is substituted for the posterior.

## Predictive distribution and checks

Posterior predictive replicates draw \((k,g)\) from the discrete posterior and then draw new channel observations from the observation model. The output reports replicated means/SDs and empirical two-sided tail-area diagnostics at each load level. Such checks are descriptive and have limited power with only three synthetic load levels.

## Uncertainty distinctions

- Measurement uncertainty: conditional Gaussian channel errors (3% baseline CV, varied in sensitivity analysis).
- Parameter uncertainty: posterior uncertainty in \(k\) and \(g\).
- Model uncertainty: variance-inflation discrepancy term and assumed residual cross-channel correlation. These are sensitivity parameters, not inferred physical properties.

## Identifiability

Deflection depends on k but not g; strain depends on g/k. Thus deflection-only leaves g at its prior, strain-only exhibits a k-g trade-off, and fusion can resolve part of that trade-off. Fusion need not materially reduce uncertainty in every parameter and can be sensitive to prior and covariance assumptions.

## Reproducibility

Run `python 05_Source_Code/Bayesian_Inference/run_v080_analysis.py` from repository root. Machine-readable outputs are in `07_Results/`. The inference module is `05_Source_Code/Bayesian_Inference/bayesian_grid_model.py`.
