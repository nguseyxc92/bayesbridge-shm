# HISTORICAL RELIABILITY SENSITIVITY RECORD — superseded by v0.8.0\n\nThis record refers to the earlier approximated reliability workflow. Current results are in `posterior_propagated_synthetic_reliability_v080.csv`.\n\n# Validation record: reliability assumption sensitivity

- Script: `05_Source_Code/Reliability_Analysis/reliability_assumption_sensitivity.py`
- Output: `07_Results/Reliability_Analysis/reliability_assumption_sensitivity.csv`
- Seed: 6502048
- Samples per scenario: 500,000
- Expected rows: 4 inference methods × 3 load CoVs × 3 discrepancy CoVs × 2 thresholds = 72.

Checks performed:
1. Python compilation succeeds.
2. Script completes and produces exactly 72 data rows plus header.
3. All probabilities lie in [0, 1].
4. All Monte Carlo standard errors are finite and nonnegative.
5. All sample counts equal 500,000.
6. No stiffness samples are non-positive.
7. Re-running with the fixed seed reproduces the same CSV SHA-256 hash.
8. The output explicitly labels all rows synthetic-only.

This is code-level and numerical reproducibility verification. It is not physical validation against the bridge.
