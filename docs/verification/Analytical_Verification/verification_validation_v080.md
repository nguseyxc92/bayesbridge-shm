# Verification and validation report — v0.8.0

Date: 2026-12-03  
Scope: corrected Bayesian inference, sensitivity analyses, synthetic reliability propagation, and regression against retained v0.6.0 structural outputs.

## Status

**Numerical release checks: PASS.**  
**Physical/bridge validation: NOT CLAIMED.**

## Methods and checks

| Check | Result | Evidence |
|---|---|---|
| Prior normalization | PASS | Both truncated-normal grid masses sum to one |
| Likelihood evaluation | PASS | Finite log likelihoods; invalid noise/correlation rejected |
| Posterior normalization | PASS | All three analysis configurations sum to one |
| Numerical stability | PASS | Log-sum-exp normalization; finite nonnegative posterior masses |
| Boundary behaviour | PASS | Remote grid boundaries may underflow to zero mass; total mass remains normalized and finite |
| Fixed-seed reproducibility | PASS | Synthetic observations and posterior arrays reproduce exactly |
| Posterior predictive checks | PASS | Replicated distributions and empirical two-sided tail areas generated for each channel/load |
| Reliability bounds | PASS | All estimates in [0,1], finite Monte Carlo errors |
| Reliability index | PASS | \(\beta=-\Phi^{-1}(P_f)\) for interior probabilities; endpoint cases return no point estimate |
| Limiting cases | PASS | \(\beta(0.5)=0\); no finite point beta asserted at Pf=0 or 1 |
| Sensitivity consistency | PASS | Deflection-only k marginal invariant to gain-prior SD; discrepancy broadens posterior in tested case |
| Correlation/discrepancy grid | PASS | All nine posterior combinations normalize and remain finite |
| Structural regression | PASS | Existing v0.6.0 trilinear reconstruction CSV remains readable and finite |
| Simulation-based recovery | PASS, limited | 20 fixed-seed synthetic replicates; truth lies in each replicate's marginal 95% interval in 20/20 k cases and 20/20 g cases |
| CSV validation | PASS | 18 CSV files parse with consistent row widths |
| Reproducibility | PASS | Two full analysis runs produced identical SHA-256 hashes for all result CSVs |
| Python compilation | PASS | All source and test modules compile |
| Automated suite | PASS | 13 tests passed |

## Development test record

The first boundary test incorrectly required strictly positive posterior mass at both extreme grid edges. A remote edge can legitimately underflow to zero in a sharply concentrated normalized posterior. The test was corrected to check finite nonnegative mass and normalization, not to demand artificial tail mass.

A subsequent test invocation initially omitted the import for the reliability-index helper; this caused one test error. The import was corrected and the full suite rerun. No failed test is being suppressed: the final suite is 13/13 passing.

## Simulation-based validation

Twenty synthetic datasets were generated at known \(k=0.80\), \(g=1.03\), with independent fixed seeds. Both marginal 95% credible intervals contained the generating value in all 20 replicates. This is a small smoke/recovery experiment, not a calibrated coverage study; 20 replicates are insufficient to establish nominal 95% repeated-sampling coverage. The mean posterior estimates over the 20 replicates were \(k=0.8026\) and \(g=1.0308\).

## Posterior predictive diagnostics

The fused posterior predictive two-sided empirical tail areas for the three synthetic load stages are:
- Deflection: 0.346, 0.612, 0.425.
- Strain: 0.771, 0.219, 0.594.

No extreme tail area is observed in this one synthetic realization. The sample is too small to establish general model adequacy.

## Sensitivity results

- Increasing assumed measurement CV from 1% to 10% increases fused k posterior SD from about 0.0046 to 0.0364.
- Increasing independent discrepancy CV from 0% to 5% increases fused k SD from about 0.0132 to 0.0235.
- The assumed cross-channel correlation can materially alter the joint posterior. For this fixed realization, increasing rho to 0.9 narrows the gain marginal, rather than uniformly broadening all parameters. This reflects the particular residual alignment and covariance geometry; it is a warning against treating correlation as a generic information discount, not evidence that high correlation improves inference.
- Fusion reduces k SD only modestly versus deflection-only in this realization (0.01395 to 0.01321), while it substantially narrows gain uncertainty (0.0500 to 0.0226). Its value is parameter-specific.

## Synthetic reliability results

With the illustrative assumptions and 500,000 samples per case:
- At L/800, fused \(P_f=0.001640\), MC SE \(=0.000057\), \(\beta=2.940\).
- At L/1000, fused \(P_f=0.032530\), MC SE \(=0.000251\), \(\beta=1.845\).
- At L/500, no failures were observed in 500,000 samples; the 95% upper probability bound is approximately \(6.0\times10^{-6}\), and no point beta is reported.

These are synthetic conditional scenario results, not bridge reliability estimates. Load, discrepancy, thresholds and response mapping are illustrative.

## Validation boundary

The v0.6.0 structural response reconstruction is not independently validated by these tests. The published Alveo Vecchio measurements are not used as Bayesian training observations in the synthetic experiment; they only set response scales. No actual bridge posterior, deterioration estimate, serviceability compliance, Eurocode compliance, operational traffic model, or bridge-specific reliability index is established.
