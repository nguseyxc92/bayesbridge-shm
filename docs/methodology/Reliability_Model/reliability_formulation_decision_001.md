# Reliability formulation decision 001: serviceability limit state

Date: 2026-11-30  
Status: formulation approved for a synthetic scenario study only. No bridge-specific reliability index is approved.

## 1. Decision

The first reliability analysis will use a deflection-based serviceability limit state. An ultimate flexural resistance limit state is deferred because the currently transcribed information does not provide a verified, complete cross-section and tendon layout for the tested T1 girder, effective prestress force at test, tendon eccentricity profile, anchorage/bond assumptions, and a validated resistance model.

The published 300 mm deflection stopping criterion is a test-safety stop rule. It is not adopted as a serviceability limit. No Eurocode or Italian-code deflection limit is assigned in this version. The serviceability threshold must be an explicit scenario input and its source/engineering rationale must be documented before any numerical reliability result is reported.

## 2. Limit-state definition

For a specified assessment load case, define

\[
G_{SLS}=\delta_{lim}-\delta_{max}(P,\boldsymbol\theta),
\]

where \(\delta_{lim}\) is the externally justified allowable deflection, \(P\) is the load effect, and \(\boldsymbol\theta\) contains uncertain structural/model parameters. Failure of the selected serviceability criterion occurs when \(G_{SLS}\leq0\).

For the deliberately simplified linear-response scenario only, use

\[
\delta_{max}(P,k,\eta)=\eta\,\delta_{ref}\frac{P}{P_{ref}}\frac{1}{k},
\]

where \(\delta_{ref}=15.91\,\mathrm{mm}\) and \(P_{ref}=2400\,\mathrm{kN}\) are the published temperature-compensated T1 P2 response scale, \(k\) is the synthetic effective-stiffness scale from the observation model, and \(\eta\) is a positive model-discrepancy multiplier. This expression is a normalized scenario response model, not a beam-theory solution and not a calibrated prediction for the actual bridge.

## 3. Bayesian updating and reliability

Let \(D\) denote the monitoring observations and \(p(\boldsymbol\theta\mid D)\) the posterior distribution. The posterior predictive probability of violating the selected serviceability criterion is

\[
P_f(D)=\int I[G_{SLS}(\boldsymbol\theta, P)\leq0]\,p(\boldsymbol\theta,P\mid D)\,d\boldsymbol\theta\,dP,
\]

where \(I[\cdot]\) is the indicator function. If load and structural parameters are independent, their joint distribution may be factorized, but that independence must be declared and justified. The reliability index is reported as \(\beta=-\Phi^{-1}(P_f)\) only when the estimated probability is strictly between zero and one and the sampling precision is adequate.

Four information states should be compared using the same load model, limit, discrepancy assumptions, and Monte Carlo sample design:

1. Prior predictive: no monitoring update.
2. Deflection-updated posterior.
3. Strain-updated posterior.
4. Fused posterior.

All four must use the same synthetic experiment and truth when evaluating method performance. The output must include \(P_f\), \(\beta\) where estimable, Monte Carlo standard error, and the number of failure samples. A zero observed failure count must not be reported as zero failure probability.

## 4. Required inputs before numerical results

The following are intentionally left unresolved. Do not silently fill them with arbitrary constants:

- \(\delta_{lim}\): allowable deflection, with code clause or clearly labeled scenario rationale.
- Assessment load model: characteristic/variable load definition, distribution, coefficient of variation, and load combination.
- Whether \(P\) represents total test-span applied load or a future operational load effect. These are not interchangeable.
- Distribution and dependence assumptions for \(k\), \(\eta\), and load.
- Posterior samples or a validated numerical representation of each posterior. Summary means and standard deviations alone are insufficient for a reliable tail-probability calculation.
- Adequate rare-event sampling method and convergence/precision checks.

## 5. Scope boundary

The current response model is linear and normalized to one published response point. It does not represent cracking, prestress loss, tendon yielding, bearing nonlinearity, support settlement, fatigue, or ultimate capacity. The Alveo test itself entered a cracked regime before the highest load stages. Therefore this SLS scenario is suitable only as a transparent methodological demonstration after its inputs are justified. It cannot support a claim about the actual bridge's safety or remaining service life.

An ultimate limit state may be introduced only after the missing geometry, prestressing, material, and resistance-model information is obtained and independently checked. If the corresponding author supplies additional data, the model can be upgraded. Otherwise the paper must retain the explicitly synthetic reliability scenario and state the limitations.

## 6. Next decision gate

Before implementing the reliability simulation, complete a short source audit for a defensible deflection criterion and define a separate operational load model. Then lock the scenario inputs in a version-controlled parameter file. Only after that should the reliability code be written and verified against a simple analytical case.
