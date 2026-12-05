# SUPERSEDED — historical v0.6/v0.7 reliability formulation\n\nThis document is retained for provenance only. Its positive-truncated-normal posterior approximation and prior N(1,0.15²) are superseded by `reliability_formulation_v080.md` and `synthetic_sls_reliability.py` is not the active driver. Do not cite its numerical outputs as current findings.\n\n# Synthetic SLS reliability model, v1

## Purpose and status
This is a controlled numerical demonstration of how an assumed stiffness posterior propagates into a deflection-based serviceability exceedance probability. It is not a reliability assessment of Alveo Vecchio and must not be presented as one.

## Limit state
\[G=\delta_{lim}-\delta_{max},\qquad P_f=P(G\leq0).\]

The response surrogate is
\[\delta_{max}=15.91\,Q\,D/k\quad[\mathrm{mm}],\]
where 15.91 mm is the published T1 temperature-compensated P2 deflection used only as a response-scale anchor; Q is a synthetic operational-load multiplier; D is an independent synthetic model-discrepancy multiplier; and k is the dimensionless effective-stiffness scale. This proportional surrogate is not a calibrated structural model.

## Random-variable assumptions
- Q is lognormal with mean 1.15 and coefficient of variation 0.20. These are illustrative assumptions, not traffic statistics or EN 1991-2 load effects.
- D is lognormal with mean 1.0 and coefficient of variation 0.05. This is an illustrative discrepancy term.
- k is sampled from positive-truncated normal distributions. The prior is N(1.0, 0.15^2); the deflection-only, strain-only, and fused cases use the posterior means and standard deviations from `07_Results/Posterior_Distributions/synthetic_fusion_posterior_summary.csv`.
- Three illustrative limits are used: L/500, L/800, and L/1000 for L=32.5 m. They are sensitivity scenarios, not verified bridge-specific or universal code criteria.

## Computation
The implementation uses 500,000 independent Monte Carlo samples per inference case, fixed seed 6502026. It reports Pf and its Monte Carlo standard error. When zero failures occur, Pf=0 is a finite-sample observation, not proof of zero risk. A one-sided approximate 95% upper bound of 3/N is reported through the corresponding beta lower bound.

## Interpretation boundary
Differences between posterior cases reflect the assumed synthetic stiffness distributions, not evidence that monitoring has changed the actual bridge's reliability. In particular, strain-only posterior stiffness is lower and less precise in the upstream synthetic inference, so its calculated exceedance probability can be higher. The fused result is not guaranteed to be more conservative or less conservative.

Before any bridge-specific reliability claim, replace this surrogate with a validated structural response model, establish operational traffic effects and load combinations from the applicable Italian National Annex and project context, verify the serviceability criterion with the responsible authority, and obtain adequate posterior samples with a defensible parameter mapping.
