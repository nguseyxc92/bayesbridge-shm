"""Controlled synthetic Bayesian fusion experiment for SHMII-14.

This is an identifiability demonstration, not a posterior assessment of the
actual Alveo Vecchio bridge. Published P2 T1 values are used only to set
response scales. Synthetic observations are generated independently.
"""

from __future__ import annotations
# HISTORICAL synthetic fusion demonstration; current inference is bayesian_grid_model.py via run_v080_analysis.py.

import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUTPUT_CSV = ROOT / "results" / "posterior_distributions" / "synthetic_fusion_posterior_summary.csv"
VALIDATION_MD = ROOT / "06_Verification_Validation" / "Analytical_Verification" / "synthetic_fusion_demo_validation.md"

# Published T1 P2 temperature-compensated values, used only as response scales.
P_REFERENCE_KN = 2400.0
DELTA_REFERENCE_MM = 15.91
STRAIN_REFERENCE_MICROSTRAIN = 171.2
A_DELTA = DELTA_REFERENCE_MM / P_REFERENCE_KN
A_STRAIN = STRAIN_REFERENCE_MICROSTRAIN / P_REFERENCE_KN

# Explicitly synthetic experiment settings.
LOADS_KN = np.array([1200.0, 1800.0, 2400.0])
TRUE_K = 0.80
TRUE_GAIN = 1.03
CV_DELTA = 0.03
CV_STRAIN = 0.03
SEED = 65014

# Truncated-normal prior/grid settings.
K_GRID = np.linspace(0.40, 1.60, 401)
GAIN_GRID = np.linspace(0.80, 1.20, 401)
K_PRIOR_MEAN, K_PRIOR_SD = 1.00, 0.25
GAIN_PRIOR_MEAN, GAIN_PRIOR_SD = 1.00, 0.05


def normal_logpdf(x: np.ndarray, mean: np.ndarray, sd: np.ndarray) -> np.ndarray:
    return -0.5 * ((x - mean) / sd) ** 2 - np.log(sd) - 0.5 * np.log(2.0 * np.pi)


def weighted_quantile(values: np.ndarray, weights: np.ndarray, q: float) -> float:
    order = np.argsort(values)
    v = values[order]
    w = weights[order]
    cdf = np.cumsum(w)
    cdf /= cdf[-1]
    return float(np.interp(q, cdf, v))


def summarize_marginal(values: np.ndarray, weights: np.ndarray) -> dict[str, float]:
    weights = weights / np.sum(weights)
    mean = float(np.sum(values * weights))
    variance = float(np.sum((values - mean) ** 2 * weights))
    return {
        "mean": mean,
        "sd": float(np.sqrt(variance)),
        "ci95_low": weighted_quantile(values, weights, 0.025),
        "ci95_high": weighted_quantile(values, weights, 0.975),
    }


def make_synthetic_data() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(SEED)
    delta_mean = A_DELTA * LOADS_KN / TRUE_K
    strain_mean = A_STRAIN * LOADS_KN * TRUE_GAIN / TRUE_K
    delta_sd = CV_DELTA * delta_mean
    strain_sd = CV_STRAIN * strain_mean
    delta_obs = rng.normal(delta_mean, delta_sd)
    strain_obs = rng.normal(strain_mean, strain_sd)
    return delta_obs, delta_sd, strain_obs, strain_sd


def posterior_for(mode: str, delta_obs: np.ndarray, strain_obs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    # Shape is (n_k, n_gain). Each grid cell is one joint parameter pair.
    k = K_GRID[:, None]
    gain = GAIN_GRID[None, :]

    log_prior_k = normal_logpdf(K_GRID, K_PRIOR_MEAN, K_PRIOR_SD)
    log_prior_gain = normal_logpdf(GAIN_GRID, GAIN_PRIOR_MEAN, GAIN_PRIOR_SD)
    log_post = log_prior_k[:, None] + log_prior_gain[None, :]

    if mode in ("deflection_only", "fused"):
        for load, observed in zip(LOADS_KN, delta_obs):
            mu = A_DELTA * load / k
            sd_model = CV_DELTA * mu
            log_post += normal_logpdf(observed, mu, sd_model)

    if mode in ("strain_only", "fused"):
        for load, observed in zip(LOADS_KN, strain_obs):
            mu = A_STRAIN * load * gain / k
            sd_model = CV_STRAIN * mu
            log_post += normal_logpdf(observed, mu, sd_model)

    log_post -= np.max(log_post)
    posterior = np.exp(log_post)
    posterior /= np.sum(posterior)
    return posterior, log_post


def marginal_summaries(posterior: np.ndarray) -> tuple[dict[str, float], dict[str, float]]:
    marginal_k = np.sum(posterior, axis=1)
    marginal_gain = np.sum(posterior, axis=0)
    return (
        summarize_marginal(K_GRID, marginal_k),
        summarize_marginal(GAIN_GRID, marginal_gain),
    )


def main() -> None:
    delta_obs, delta_sd, strain_obs, strain_sd = make_synthetic_data()
    modes = ("deflection_only", "strain_only", "fused")
    rows: list[dict[str, float | str]] = []
    posterior_cache = {}

    for mode in modes:
        posterior, _ = posterior_for(mode, delta_obs, strain_obs)
        posterior_cache[mode] = posterior
        k_stats, gain_stats = marginal_summaries(posterior)
        for parameter, truth, stats in (
            ("effective_stiffness_scale_k", TRUE_K, k_stats),
            ("strain_channel_gain_g", TRUE_GAIN, gain_stats),
        ):
            rows.append({
                "analysis": mode,
                "parameter": parameter,
                "synthetic_truth": truth,
                **stats,
            })

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    # Basic numerical checks. The fused k interval should be finite and the
    # posterior must normalize; all three runs share the same synthetic data.
    checks = []
    for mode, posterior in posterior_cache.items():
        checks.append((f"{mode} posterior sums to one", abs(float(posterior.sum()) - 1.0) < 1e-10))
        checks.append((f"{mode} posterior contains only finite nonnegative values",
                       bool(np.all(np.isfinite(posterior)) and np.all(posterior >= 0.0))))

    fused_k, fused_gain = marginal_summaries(posterior_cache["fused"])
    checks.append(("fused stiffness posterior has finite 95% interval",
                   np.isfinite(fused_k["ci95_low"]) and np.isfinite(fused_k["ci95_high"])))
    checks.append(("fused gain posterior has finite 95% interval",
                   np.isfinite(fused_gain["ci95_low"]) and np.isfinite(fused_gain["ci95_high"])))

    lines = [
        "# Synthetic Bayesian fusion demonstration: validation record",
        "",
        "Date: 2026-11-30  ",
        "Status: numerical smoke checks passed if all checks below are PASS",
        "",
        "## Synthetic setup",
        "",
        f"- Reference scale: T1 P2, {P_REFERENCE_KN:.0f} kN, {DELTA_REFERENCE_MM:.2f} mm, {STRAIN_REFERENCE_MICROSTRAIN:.1f} microstrain.",
        f"- Synthetic loads: {', '.join(f'{x:.0f}' for x in LOADS_KN)} kN.",
        f"- Synthetic truth: k={TRUE_K:.3f}, g={TRUE_GAIN:.3f}.",
        f"- Assumed synthetic observation CV: deflection={CV_DELTA:.1%}, strain={CV_STRAIN:.1%}.",
        f"- Random seed: {SEED}.",
        "- Analyses: deflection-only, strain-only, and fused.",
        "",
        "## Synthetic observations",
        "",
        "| Load (kN) | Deflection (mm) | Strain (microstrain) |",
        "|---:|---:|---:|",
    ]
    for load, d, e in zip(LOADS_KN, delta_obs, strain_obs):
        lines.append(f"| {load:.0f} | {d:.5f} | {e:.5f} |")
    lines.extend(["", "## Posterior summaries", "", "| Analysis | Parameter | Truth | Posterior mean | Posterior SD | 95% interval |", "|---|---|---:|---:|---:|---:|"])
    for row in rows:
        lines.append(
            f"| {row['analysis']} | {row['parameter']} | {row['synthetic_truth']:.4f} | "
            f"{row['mean']:.5f} | {row['sd']:.5f} | [{row['ci95_low']:.5f}, {row['ci95_high']:.5f}] |"
        )
    lines.extend(["", "## Numerical checks", ""])
    for name, passed in checks:
        lines.append(f"- {'PASS' if passed else 'FAIL'}: {name}.")
    lines.extend([
        "",
        "## Interpretation boundary",
        "",
        "These are synthetic observations and synthetic posterior distributions. They are not measured Alveo Vecchio stiffness, sensor calibration, deterioration, or reliability results. The 3% noise CV and prior on the strain-channel gain are analyst-selected assumptions. Prior sensitivity and model discrepancy remain to be tested.",
        "",
        f"Posterior summary CSV: `{OUTPUT_CSV.relative_to(ROOT).as_posix()}`.",
        "",
    ])
    VALIDATION_MD.parent.mkdir(parents=True, exist_ok=True)
    VALIDATION_MD.write_text("\n".join(lines), encoding="utf-8")

    print(f"Wrote {OUTPUT_CSV}")
    print(f"Wrote {VALIDATION_MD}")
    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'}: {name}")
    if not all(passed for _, passed in checks):
        raise SystemExit("One or more numerical checks failed")


if __name__ == "__main__":
    main()
