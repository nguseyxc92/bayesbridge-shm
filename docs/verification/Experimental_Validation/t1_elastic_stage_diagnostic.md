# T1 elastic-stage response diagnostic

## Source and scope

Values are transcribed from Tonelli et al. (2023), Table 10, p. 889. The analysis uses temperature-compensated measurements and absolute response magnitudes. Applied load is the total load applied to the span, not a per-girder load.

The paper labels stage I as elastic over 0-3,600 kN, while its T1 crack-opening discussion reports first crack at 3,300 kN during P3. We preserve both statements rather than resolving the small threshold inconsistency ourselves. P1 and P2 are pre-crack observations; P3 at 4,800 kN is post-crack and is not used to calibrate the elastic reference.

## Two-point reference-line diagnostic

For each response channel, an origin-constrained reference y = cP was fitted to P1 and P2. Its P3 prediction is an extrapolation outside the pre-cracking calibration range. The error is not a validation score and must not be interpreted as a measured deterioration percentage.

| Channel | Location | P3 reference prediction | P3 measured | P3 difference |
|---|---|---:|---:|---:|
| deflection | midspan | 30.49 mm | 73.29 mm | +140.4% |
| concrete_strain | bottom_midspan | 316.8 microstrain | 1436 microstrain | +353.3% |
| bearing_crushing | abutment | 1.482 mm | 3.329 mm | +124.6% |
| bearing_crushing | pier | 1.991 mm | 3.687 mm | +85.2% |

## Interpretation and limitations

1. The published load-stage classification, not a fitted stiffness threshold, defines the elastic calibration window.
2. The P1-P2 measurements are two load-stage summaries, not a dense load-response history. The origin-constrained line is a compact reference, not a calibrated finite-element or beam model.
3. P3 occurs after the reported T1 first-crack load. Its deviation from the P1-P2 line demonstrates why the pre-cracking model should not be extrapolated through cracking.
4. This analysis does not estimate EI, material deterioration, prestress loss, or structural reliability.
5. The full time histories and sensor-level uncertainty remain necessary for a stronger statistical likelihood. The paper's Table 10 alone does not supply enough observations to estimate a robust measurement-noise model.

## Reproduction

Run from the repository root:

```bash
python 05_Source_Code/Structural_Models/elastic_stage_diagnostic.py
```

Output: `07_Results/Structural_Response/t1_elastic_stage_diagnostic.csv`.
