# Alveo geometry and load reconstruction validation

Status: passed for source transcription and arithmetic allocation only.

The evidence register was prepared from Tonelli et al. (2023), especially the case-study description, load configuration, load-test calendar, structural modelling section, and Tables 13–14.

The executable allocation script was run from the repository root:

```bash
python 05_Source_Code/Structural_Models/alveo_load_phase_reconstruction.py
```

Checks:
- Five source-reported load phases are represented.
- Equal allocation across four girders preserves each reported total.
- P5 uses the actual stopped load of 9300 kN, while 9600 kN remains identified as planned.
- The longitudinal ballast footprint is explicitly marked unresolved.

This is not structural-model validation. No EI, cross-section properties, tendon coordinates, or actual beam deflection prediction are calculated. The source-reported trilinear T1 stiffness values are not interpreted as EI.
