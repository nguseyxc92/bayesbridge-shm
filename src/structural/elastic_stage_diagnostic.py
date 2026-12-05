#!/usr/bin/env python3
"""Audit the published T1 response in the reported pre-cracking load stages.

This script does not infer EI. It calculates measured response-per-load
coefficients and a two-point P1-P2 origin-constrained reference line. P3 is
reported separately because it exceeds the reported first-crack load for T1.
"""
from __future__ import annotations
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/published/alveo_vecchio_table10_t1.csv"
OUTPUT = ROOT / "results/structural_response/t1_elastic_stage_diagnostic.csv"
REPORT = ROOT / "06_Verification_Validation/Experimental_Validation/t1_elastic_stage_diagnostic.md"


def read_data():
    with INPUT.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = {}
    for r in rows:
        key = (r["measurement"], r["location"], r["phase"])
        out[key] = {
            "load": float(r["total_applied_load_kN"]),
            "value": abs(float(r["temperature_compensated"])),
            "unit": r["unit"],
        }
    return out


def main():
    data = read_data()
    records = []
    diagnostics = []
    for (measurement, location), unit in [
        (("deflection", "midspan"), "mm"),
        (("concrete_strain", "bottom_midspan"), "microstrain"),
        (("bearing_crushing", "abutment"), "mm"),
        (("bearing_crushing", "pier"), "mm"),
    ]:
        points = []
        for phase in ("P1", "P2", "P3"):
            d = data[(measurement, location, phase)]
            points.append((phase, d["load"], d["value"]))
            records.append({
                "measurement": measurement,
                "location": location,
                "phase": phase,
                "total_load_kN": d["load"],
                "absolute_TC_value": d["value"],
                "unit": unit,
                "response_per_total_kN": d["value"] / d["load"],
                "reference_line_prediction": "",
                "reference_line_error_percent": "",
                "interpretation": "P1-P2 reported elastic-stage observations" if phase in ("P1", "P2") else "P3 post-first-crack observation for T1; not used for elastic calibration",
            })
        # Fit y = c*P through origin using P1 and P2 only.
        p12 = points[:2]
        c = sum(p*y for _, p, y in p12) / sum(p*p for _, p, y in p12)
        p3, y3 = points[2][1], points[2][2]
        pred3 = c * p3
        err3 = 100.0 * (y3 - pred3) / pred3
        diagnostics.append((measurement, location, c, pred3, y3, err3, unit))
        # Fill P3 prediction fields, clearly diagnostic extrapolation only.
        records[-1]["reference_line_prediction"] = pred3
        records[-1]["reference_line_error_percent"] = err3
        records[-1]["interpretation"] += "; extrapolation shown only to illustrate loss of elastic-model validity"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(records[0].keys()))
        w.writeheader(); w.writerows(records)

    lines = [
        "# T1 elastic-stage response diagnostic",
        "",
        "## Source and scope",
        "",
        "Values are transcribed from Tonelli et al. (2023), Table 10, p. 889. The analysis uses temperature-compensated measurements and absolute response magnitudes. Applied load is the total load applied to the span, not a per-girder load.",
        "",
        "The paper labels stage I as elastic over 0-3,600 kN, while its T1 crack-opening discussion reports first crack at 3,300 kN during P3. We preserve both statements rather than resolving the small threshold inconsistency ourselves. P1 and P2 are pre-crack observations; P3 at 4,800 kN is post-crack and is not used to calibrate the elastic reference.",
        "",
        "## Two-point reference-line diagnostic",
        "",
        "For each response channel, an origin-constrained reference y = cP was fitted to P1 and P2. Its P3 prediction is an extrapolation outside the pre-cracking calibration range. The error is not a validation score and must not be interpreted as a measured deterioration percentage.",
        "",
        "| Channel | Location | P3 reference prediction | P3 measured | P3 difference |",
        "|---|---|---:|---:|---:|",
    ]
    for m, loc, c, pred, obs, err, unit in diagnostics:
        lines.append(f"| {m} | {loc} | {pred:.4g} {unit} | {obs:.4g} {unit} | {err:+.1f}% |")
    lines += [
        "",
        "## Interpretation and limitations",
        "",
        "1. The published load-stage classification, not a fitted stiffness threshold, defines the elastic calibration window.",
        "2. The P1-P2 measurements are two load-stage summaries, not a dense load-response history. The origin-constrained line is a compact reference, not a calibrated finite-element or beam model.",
        "3. P3 occurs after the reported T1 first-crack load. Its deviation from the P1-P2 line demonstrates why the pre-cracking model should not be extrapolated through cracking.",
        "4. This analysis does not estimate EI, material deterioration, prestress loss, or structural reliability.",
        "5. The full time histories and sensor-level uncertainty remain necessary for a stronger statistical likelihood. The paper's Table 10 alone does not supply enough observations to estimate a robust measurement-noise model.",
        "",
        "## Reproduction",
        "",
        "Run from the repository root:",
        "",
        "```bash",
        "python src/structural/elastic_stage_diagnostic.py",
        "```",
        "",
        "Output: `results/structural_response/t1_elastic_stage_diagnostic.csv`.",
    ]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    print(f"Wrote {REPORT.relative_to(ROOT)}")
    for m, loc, c, pred, obs, err, unit in diagnostics:
        print(f"{m}/{loc}: P3 reference={pred:.6g} {unit}, observed={obs:.6g} {unit}, difference={err:+.2f}%")

if __name__ == "__main__":
    main()
