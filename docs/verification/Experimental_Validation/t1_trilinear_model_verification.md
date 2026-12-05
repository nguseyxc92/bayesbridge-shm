# T1 trilinear model verification

Status: automated mathematical checks passed. This is implementation verification, not independent experimental validation.

The implementation reproduces the source-reported T1 segment slopes and transition loads from Tonelli et al. (2023), Fig. 18b, Tables 13–14.

Command:
```bash
python 05_Source_Code/Structural_Models/t1_trilinear_load_deflection.py
```

Checks:
- PASS: zero load gives zero deflection
- PASS: nonnegative load gives nonnegative deflection
- PASS: continuity at I-II transition
- PASS: continuity at II-III transition
- PASS: elastic branch slope matches 131.71 kN/mm
- PASS: cracked branch slope matches 23.82 kN/mm
- PASS: post-failure branch slope matches 8.40 kN/mm
- PASS: T1 I-II transition is 3800 kN
- PASS: T1 II-III transition is 8700 kN
- PASS: P5 uses actual 9300 kN stop load
- PASS: deflection increases monotonically over sampled load range

## Scope limitations

- The model is a direct continuous piecewise-linear reconstruction of the reported idealised T1 response.
- It is not a new curve fit to the original sensor time series.
- It does not identify EI or recreate the ballast footprint.
- The reported transition loads are used on the total-load coordinate, consistent with the paper's plotted response.
- Table 10 values are shown as separate published measurements for descriptive comparison only.
