#!/usr/bin/env python3
"""Reconstruct source-reported total and nominal per-girder Alveo test loads.

This does not reconstruct the longitudinal ballast footprint or calculate bridge
response. Equal sharing among four girders is stated by Tonelli et al. (2023).
"""
from __future__ import annotations
import csv
from pathlib import Path

PHASES = [
    ("P1", 1200.0, "published phase total"),
    ("P2", 2400.0, "published phase total"),
    ("P3", 4800.0, "published phase total"),
    ("P4", 7200.0, "published phase total"),
    ("P5_actual_stop", 9300.0, "actual stopped load; 9600 kN was planned"),
]
N_GIRDERS = 4


def reconstruct_rows():
    rows = []
    for phase, total, note in PHASES:
        per_girder = total / N_GIRDERS
        rows.append({
            "phase": phase,
            "total_load_kN": total,
            "number_of_girders": N_GIRDERS,
            "nominal_load_per_girder_kN": per_girder,
            "allocation_basis": "equal distribution explicitly reported by source",
            "longitudinal_footprint_status": "not reconstructed",
            "note": note,
        })
    return rows


def verify(rows):
    assert len(rows) == 5
    assert [r["nominal_load_per_girder_kN"] for r in rows] == [300, 600, 1200, 1800, 2325]
    for r in rows:
        assert abs(r["nominal_load_per_girder_kN"] * N_GIRDERS - r["total_load_kN"]) < 1e-10
        assert r["longitudinal_footprint_status"] == "not reconstructed"
    return [
        "PASS: five published load phases represented",
        "PASS: equal four-girder allocation preserves each phase total",
        "PASS: P5 uses actual 9300 kN stop load, not planned 9600 kN",
        "PASS: longitudinal load footprint explicitly remains unresolved",
    ]


def main():
    out = Path("results/structural_response/alveo_published_load_phase_allocation.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = reconstruct_rows()
    checks = verify(rows)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("\n".join(checks))
    print(f"Wrote {out}")

if __name__ == "__main__":
    main()
