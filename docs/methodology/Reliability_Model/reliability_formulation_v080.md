# Reliability formulation v0.8.0 — synthetic scenario only

## Limit state and resistance/demand interpretation

The scenario uses a deflection serviceability exceedance limit state:
\[
G(\theta,Q,D)=\delta_{\lim}-\delta_{\max},\quad
\delta_{\max}=15.91\,Q\,D/k,\quad P_f=P(G\le0).
\]
Here the resistance-side capacity is represented by the allowable deflection \(\delta_{\lim}\); demand is the surrogate maximum deflection. \(k\) is the dimensionless stiffness scale, \(Q\) is a synthetic operational-load multiplier and \(D\) is a synthetic model-discrepancy multiplier. This is not a calibrated bridge response model.

## Probability assumptions

- \(k\): drawn from the normalized discrete prior \(TN_{[0.4,1.6]}(1,0.25^2)\), or directly from the relevant discrete joint Bayesian posterior mass. No posterior moment-matching is performed.
- \(Q\): lognormal with mean 1.15 and CoV 0.20.
- \(D\): independent lognormal with mean 1.0 and CoV 0.05.
- \(Q,D,k\) are mutually independent in this scenario. This is a declared simplifying assumption, not established physical independence.
- Span \(L=32.5\) m; thresholds \(L/500=65.0\) mm, \(L/800=40.625\) mm, and \(L/1000=32.5\) mm are illustrative analytical scenarios only.

## Estimator

The code uses 500,000 Monte Carlo samples per inference/threshold case and fixed seeds. \(\hat P_f=n_f/N\), with binomial Monte Carlo standard error \(\sqrt{\hat P_f(1-\hat P_f)/N}\). When \(0<n_f<N\), \(\hat\beta=-\Phi^{-1}(\hat P_f)\). For zero observed failures no point beta is reported; the one-sided 95% upper probability bound \(1-0.05^{1/N}\) is reported instead. A point beta from a zero-event simulation would be misleading.

## Interpretation

All probabilities are synthetic conditional scenario results, not estimates of actual Alveo Vecchio reliability. The test load history is not operational traffic. The response scale anchor is not an influence coefficient or EI. No Eurocode compliance is claimed. No governing project threshold, Italian National Annex load combination, traffic spectrum, resistance model or bridge-specific posterior is available. The analysis does not support a bridge safety decision.
