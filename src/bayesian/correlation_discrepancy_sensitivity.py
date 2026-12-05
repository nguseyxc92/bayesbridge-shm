"""Sensitivity to cross-channel residual correlation and model discrepancy.

The synthetic observations are held fixed. This script changes only the
assumed bivariate residual correlation and independent additive discrepancy
fraction in the likelihood. It is a model-robustness experiment, not a
calibration of actual Alveo Vecchio monitoring errors.
"""
from __future__ import annotations

import csv
import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
BASE_SCRIPT = ROOT / "src" / "bayesian" / "synthetic_fusion_demo.py"
OUTPUT = ROOT / "results" / "prior_sensitivity" / "correlation_discrepancy_sensitivity.csv"
REPORT = ROOT / "06_Verification_Validation" / "Analytical_Verification" / "correlation_discrepancy_sensitivity_validation.md"
RHO_VALUES = (0.0, 0.5, 0.9)
DISCREPANCY_CV_VALUES = (0.0, 0.02, 0.05)
K_GRID = np.linspace(0.40, 1.60, 301)
G_GRID = np.linspace(0.40, 1.60, 301)


def load_base():
    spec = importlib.util.spec_from_file_location("synthetic_fusion_demo", BASE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load baseline synthetic model")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def marginal_summary(grid: np.ndarray, weights: np.ndarray):
    weights = weights / weights.sum()
    mean = float(np.sum(grid * weights))
    sd = float(np.sqrt(np.sum((grid - mean) ** 2 * weights)))
    cdf = np.cumsum(weights)
    lo = float(np.interp(0.025, cdf, grid))
    hi = float(np.interp(0.975, cdf, grid))
    return mean, sd, lo, hi


def fused_posterior(base, delta_obs, strain_obs, rho: float, discrepancy_cv: float):
    k = K_GRID[:, None]
    g = G_GRID[None, :]
    logp = (base.normal_logpdf(K_GRID, base.K_PRIOR_MEAN, base.K_PRIOR_SD)[:, None]
            + base.normal_logpdf(G_GRID, 1.0, 0.05)[None, :])
    for load, yd, ye in zip(base.LOADS_KN, delta_obs, strain_obs):
        md = base.A_DELTA * load / k
        me = base.A_STRAIN * load * g / k
        sd = np.sqrt((base.CV_DELTA * md) ** 2 + (discrepancy_cv * md) ** 2)
        se = np.sqrt((base.CV_STRAIN * me) ** 2 + (discrepancy_cv * me) ** 2)
        cov = rho * sd * se
        det = sd**2 * se**2 - cov**2
        rd = yd - md
        re = ye - me
        quad = (se**2 * rd**2 - 2.0 * cov * rd * re + sd**2 * re**2) / det
        logdet = np.log(det)
        logp += -0.5 * (quad + logdet + 2.0 * np.log(2.0 * np.pi))
    logp -= np.max(logp)
    p = np.exp(logp)
    p /= p.sum()
    return p


def main():
    base = load_base()
    delta_obs, _, strain_obs, _ = base.make_synthetic_data()
    rows = []
    checks = []
    for rho in RHO_VALUES:
        for disc in DISCREPANCY_CV_VALUES:
            p = fused_posterior(base, delta_obs, strain_obs, rho, disc)
            checks.append((f"rho={rho:.1f}, discrepancy={disc:.2f}: posterior normalized",
                           abs(float(p.sum()) - 1.0) < 1e-10))
            checks.append((f"rho={rho:.1f}, discrepancy={disc:.2f}: finite nonnegative posterior",
                           bool(np.all(np.isfinite(p)) and np.all(p >= 0.0))))
            for name, grid, weights, truth in (
                ("effective_stiffness_scale_k", K_GRID, p.sum(axis=1), base.TRUE_K),
                ("strain_channel_gain_g", G_GRID, p.sum(axis=0), base.TRUE_GAIN),
            ):
                mean, sd, lo, hi = marginal_summary(grid, weights)
                rows.append({
                    "assumed_cross_channel_rho": rho,
                    "added_model_discrepancy_cv": disc,
                    "parameter": name,
                    "synthetic_truth": truth,
                    "posterior_mean": mean,
                    "posterior_sd": sd,
                    "ci95_low": lo,
                    "ci95_high": hi,
                    "truth_inside_ci95": lo <= truth <= hi,
                })
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# Cross-channel correlation and model-discrepancy sensitivity", "",
        "Date: 2026-11-30  ",
        "Status: controlled synthetic likelihood sensitivity; not an experimental bridge assessment.", "",
        "## Method", "",
        "The fixed synthetic observations from the baseline experiment are reused. The fused likelihood is replaced by a bivariate Gaussian likelihood at each load level. The standardized residual correlation between deflection and strain is varied over rho = 0.0, 0.5, and 0.9. An additional independent model-discrepancy coefficient of variation is combined in quadrature with each channel's 3% observation-error CV. The gain prior SD remains 5%.", "",
        "The discrepancy term is a deliberately simplified independent variance inflation. It is not a full stochastic-process discrepancy model and does not capture persistent bias or correlation across load stages.", "",
        "## Posterior summaries", "",
        "| Assumed rho | Added discrepancy CV | Parameter | Posterior mean | Posterior SD | 95% interval | Truth inside interval |",
        "|---:|---:|---|---:|---:|---:|:---:|",
    ]
    for r in rows:
        lines.append(f"| {r['assumed_cross_channel_rho']:.1f} | {r['added_model_discrepancy_cv']:.2f} | {r['parameter']} | {r['posterior_mean']:.5f} | {r['posterior_sd']:.5f} | [{r['ci95_low']:.5f}, {r['ci95_high']:.5f}] | {'Yes' if r['truth_inside_ci95'] else 'No'} |")
    lines.extend(["", "## Numerical checks", ""])
    for name, passed in checks:
        lines.append(f"- {'PASS' if passed else 'FAIL'}: {name}.")
    lines.extend(["", "## Interpretation limits", "",
        "These results quantify sensitivity to assumed residual correlation and variance inflation for one fixed synthetic realization. The observations were originally generated under independent 3% channel errors and no added discrepancy. Therefore, this is a likelihood-assumption stress test, not a repeated-sampling coverage study. A high assumed correlation reduces the effective amount of independent cross-channel information. Added discrepancy generally broadens posterior distributions. Neither rho nor discrepancy CV is estimated from the published Alveo Vecchio data.", "",
        "A more realistic future model should consider persistent calibration effects, load-stage correlation, temperature effects, and structured discrepancy functions. Those terms require additional monitoring data or carefully justified synthetic scenarios.", "",
        f"Output CSV: `{OUTPUT.relative_to(ROOT).as_posix()}`.", ""])
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'}: {name}")
    print(f"Wrote {OUTPUT}")
    print(f"Wrote {REPORT}")
    if not all(ok for _, ok in checks):
        raise SystemExit("Correlation/discrepancy validation failed")


if __name__ == "__main__":
    main()
