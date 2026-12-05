#!/usr/bin/env python3
"""Source-parameterised continuous trilinear T1 load-deflection idealisation.

The independent variable is the total applied test load reported in the paper
(kN). Deflection magnitude is positive downward (mm). The reported k values
are treated as segment slopes dP/d(delta), in kN/mm, with continuity at the
published state-transition loads. This is a reduced-order reproduction of the
published idealisation, not a beam EI model or a fresh fit to raw sensor data.
"""
from __future__ import annotations
import csv
from pathlib import Path

K1 = 131.71  # kN/mm, T1 state I
K2 = 23.82   # kN/mm, T1 state II
K3 = 8.40    # kN/mm, T1 state III
P12 = 3800.0 # kN, T1 I-II transition, total applied load
P23 = 8700.0 # kN, T1 II-III transition, total applied load
LOAD_PHASES = [
    ("P1", 1200.0, "published phase total"),
    ("P2", 2400.0, "published phase total"),
    ("P3", 4800.0, "published phase total"),
    ("P4", 7200.0, "published phase total"),
    ("P5_actual_stop", 9300.0, "actual stop load; 9600 kN planned"),
]

D12 = P12 / K1
D23 = D12 + (P23 - P12) / K2

def t1_deflection(load_kN: float) -> float:
    """Continuous piecewise-linear T1 deflection magnitude in mm."""
    if load_kN < 0:
        raise ValueError("Applied load must be nonnegative")
    if load_kN <= P12:
        return load_kN / K1
    if load_kN <= P23:
        return D12 + (load_kN - P12) / K2
    return D23 + (load_kN - P23) / K3

def phase_rows():
    rows=[]
    for phase, load, note in LOAD_PHASES:
        d=t1_deflection(load)
        if load <= P12: state="I_elastic"
        elif load <= P23: state="II_cracked"
        else: state="III_post_failure"
        rows.append({
            "phase":phase,
            "total_applied_load_kN":load,
            "t1_model_deflection_magnitude_mm":d,
            "active_state":state,
            "reported_t1_segment_slope_kN_per_mm": K1 if state=="I_elastic" else K2 if state=="II_cracked" else K3,
            "source_basis":note
        })
    return rows

def verify():
    checks=[]
    def ck(name, ok):
        if not ok: raise AssertionError(name)
        checks.append("PASS: "+name)
    ck("zero load gives zero deflection", t1_deflection(0)==0)
    ck("nonnegative load gives nonnegative deflection", all(t1_deflection(p)>=0 for p in [0,1,1200,3800,4800,8700,9300]))
    ck("continuity at I-II transition", abs(t1_deflection(P12)-D12)<1e-12)
    ck("continuity at II-III transition", abs(t1_deflection(P23)-D23)<1e-12)
    ck("elastic branch slope matches 131.71 kN/mm", abs((2400-1200)/(t1_deflection(2400)-t1_deflection(1200))-K1)<1e-9)
    ck("cracked branch slope matches 23.82 kN/mm", abs((4800-3800)/(t1_deflection(4800)-t1_deflection(3800))-K2)<1e-9)
    ck("post-failure branch slope matches 8.40 kN/mm", abs((9300-8700)/(t1_deflection(9300)-t1_deflection(8700))-K3)<1e-9)
    ck("T1 I-II transition is 3800 kN", P12==3800)
    ck("T1 II-III transition is 8700 kN", P23==8700)
    ck("P5 uses actual 9300 kN stop load", LOAD_PHASES[-1][1]==9300)
    ck("deflection increases monotonically over sampled load range", all(t1_deflection(p2)>=t1_deflection(p1) for p1,p2 in zip(range(0,9600,100),range(100,9700,100))))
    return checks

def write_csv(path: Path):
    rows=phase_rows()
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    return rows

if __name__=="__main__":
    out=Path("results/structural_response/t1_trilinear_load_deflection_reconstruction.csv")
    print("\n".join(verify()))
    rows=write_csv(out)
    print(f"Wrote {out}")
    for r in rows: print(r)
