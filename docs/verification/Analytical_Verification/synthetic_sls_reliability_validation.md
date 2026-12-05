# HISTORICAL RELIABILITY VERIFICATION — superseded by v0.8.0\n\nThis record documents the earlier moment-matched reliability implementation. It is retained for provenance; use the v0.8.0 posterior-propagation validation report and outputs for current results.\n\n# Synthetic SLS reliability validation record

- Script: `05_Source_Code/Reliability_Analysis/synthetic_sls_reliability.py`
- Seed: 6502026
- Samples per inference case: 500,000
- Cases: prior, deflection-only posterior, strain-only posterior, fused posterior
- Thresholds: L/500, L/800, L/1000 for 32.5 m

Checks performed:
1. Script compiles with `python -m py_compile`.
2. All 12 result rows have finite nonnegative Pf and Monte Carlo standard error.
3. All probabilities lie in [0,1].
4. Beta is reported only when at least one failure is observed. Zero-event cases carry a finite-sample beta lower bound instead of an infinite point estimate.
5. Repeated execution with the fixed seed reproduces the same CSV hash.
6. Outputs are explicitly labelled synthetic.

Limitations: Monte Carlo precision is inadequate for very small probabilities. The surrogate load multiplier, discrepancy distribution, stiffness distributions, and L/n thresholds are illustrative. This is code verification of a synthetic experiment, not experimental validation or a code-compliant bridge assessment.
