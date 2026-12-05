#!/usr/bin/env python3
"""Linear Euler-Bernoulli simply supported beam response calculator.

Loads are downward and deflections are returned as positive downward values.
This is a generic verification tool, not an identified Alveo Vecchio model.
"""
from __future__ import annotations
import argparse
import csv
from pathlib import Path
import numpy as np


def _validate(L: float, EI: float, x: np.ndarray) -> None:
    if not np.isfinite(L) or L <= 0 or not np.isfinite(EI) or EI <= 0:
        raise ValueError("L and EI must be finite and positive")
    if np.any(~np.isfinite(x)) or np.any(x < 0) or np.any(x > L):
        raise ValueError("All evaluation positions must lie in [0, L]")


def point_load_response(L: float, EI: float, P: float, a: float, x: np.ndarray):
    """Return deflection, bending moment and reactions for point load P at a."""
    x = np.asarray(x, dtype=float)
    _validate(L, EI, x)
    if not np.isfinite(P) or P < 0 or not 0 <= a <= L:
        raise ValueError("P must be nonnegative and load position a in [0, L]")
    b = L - a
    R_left, R_right = P * b / L, P * a / L
    moment = R_left * x - P * np.maximum(x - a, 0.0)
    left = x <= a
    deflection = np.empty_like(x)
    if a == 0 or a == L or P == 0:
        deflection.fill(0.0)
    else:
        deflection[left] = (P * b * x[left] / (6.0 * L * EI)) * (L**2 - b**2 - x[left]**2)
        xr = L - x[~left]
        deflection[~left] = (P * a * xr / (6.0 * L * EI)) * (L**2 - a**2 - xr**2)
    return deflection, moment, R_left, R_right


def full_udl_response(L: float, EI: float, w: float, x: np.ndarray):
    """Return response for a uniform load w over the complete span."""
    x = np.asarray(x, dtype=float)
    _validate(L, EI, x)
    if not np.isfinite(w) or w < 0:
        raise ValueError("w must be finite and nonnegative")
    moment = w * x * (L - x) / 2.0
    deflection = w * x * (L**3 - 2.0 * L * x**2 + x**3) / (24.0 * EI)
    return deflection, moment, w * L / 2.0, w * L / 2.0


def multiple_point_load_response(L: float, EI: float, loads, x: np.ndarray):
    """Superpose point-load responses. loads is an iterable of (P, a)."""
    x = np.asarray(x, dtype=float)
    _validate(L, EI, x)
    total_d = np.zeros_like(x)
    total_m = np.zeros_like(x)
    rl = rr = 0.0
    for P, a in loads:
        d, m, rli, rri = point_load_response(L, EI, float(P), float(a), x)
        total_d += d
        total_m += m
        rl += rli
        rr += rri
    return total_d, total_m, rl, rr


def run_verification(output: Path) -> list[str]:
    L, EI = 32.5, 1.0e11
    x = np.linspace(0.0, L, 1001)
    checks = []
    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(f"PASS: {name}")

    P = 1000.0
    d, m, rl, rr = point_load_response(L, EI, P, L/2, x)
    d_mid = point_load_response(L, EI, P, L/2, np.array([L/2]))[0][0]
    expected_mid = P * L**3 / (48.0 * EI)
    check("central point-load midspan deflection matches PL^3/(48EI)", np.isclose(d_mid, expected_mid, rtol=1e-12))
    check("central point-load reactions are equal", np.isclose(rl, P/2) and np.isclose(rr, P/2))
    check("central point-load maximum moment is PL/4", np.isclose(np.max(m), P*L/4))
    check("point-load deflection is zero at both supports", np.isclose(d[0], 0) and np.isclose(d[-1], 0))

    w = 12.0
    du, mu, rlu, rru = full_udl_response(L, EI, w, x)
    du_mid = full_udl_response(L, EI, w, np.array([L/2]))[0][0]
    expected_udl = 5.0 * w * L**4 / (384.0 * EI)
    check("full-span UDL midspan deflection matches 5wL^4/(384EI)", np.isclose(du_mid, expected_udl, rtol=1e-12))
    check("full-span UDL reactions are wL/2", np.isclose(rlu, w*L/2) and np.isclose(rru, w*L/2))
    check("full-span UDL maximum moment is wL^2/8", np.isclose(np.max(mu), w*L**2/8))
    check("UDL deflection is zero at both supports", np.isclose(du[0], 0) and np.isclose(du[-1], 0))

    loads = [(400.0, 8.0), (600.0, 21.0)]
    dm, mm, rlm, rrm = multiple_point_load_response(L, EI, loads, x)
    d1, m1, rl1, rr1 = point_load_response(L, EI, *loads[0], x)
    d2, m2, rl2, rr2 = point_load_response(L, EI, *loads[1], x)
    check("multiple point loads satisfy linear superposition", np.allclose(dm, d1+d2) and np.allclose(mm, m1+m2))
    check("multiple point-load reactions satisfy equilibrium", np.isclose(rlm, rl1+rl2) and np.isclose(rrm, rr1+rr2))
    check("multiple-load support deflections are zero", np.isclose(dm[0], 0) and np.isclose(dm[-1], 0))

    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["x_m", "point_load_deflection_m", "point_load_moment_Nm", "udl_deflection_m", "udl_moment_Nm", "multiple_point_deflection_m", "multiple_point_moment_Nm"])
        for row in zip(x, d, m, du, mu, dm, mm):
            writer.writerow([f"{v:.12g}" for v in row])
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="results/structural_response/beam_solver_verification_examples.csv")
    args = parser.parse_args()
    checks = run_verification(Path(args.output))
    print("\n".join(checks))
    print(f"Wrote response examples to {args.output}")


if __name__ == "__main__":
    main()
