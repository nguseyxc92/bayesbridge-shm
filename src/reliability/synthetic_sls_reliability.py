"""SUPERSEDED historical reliability implementation. Do not use for current results; see reliability_grid_propagation.py and run_v080_analysis.py."""
"""Synthetic SLS reliability sensitivity experiment. Not an Alveo Vecchio assessment."""
from pathlib import Path
import csv
import numpy as np

SEED = 6502026
N = 500_000
SPAN_M = 32.5
DELTA_REF_MM = 15.91  # published T1 P2 TC response, used only as response-scale anchor
LIMITS = {"L_over_500": SPAN_M * 1000 / 500,
          "L_over_800": SPAN_M * 1000 / 800,
          "L_over_1000": SPAN_M * 1000 / 1000}
# Synthetic operational load multiplier: mean 1.15, CoV 0.20.
Q_MEAN, Q_COV = 1.15, 0.20
# Synthetic model-discrepancy multiplier: mean 1.0, CoV 0.05.
D_MEAN, D_COV = 1.0, 0.05
POST = {
    "prior": (1.0, 0.15),
    "deflection_only": (0.8082476398570309, 0.013953188593902717),
    "strain_only": (0.7765411791858582, 0.0401846000712271),
    "fused": (0.8042672631124772, 0.013214430933682719),
}

def lognormal_mu_sigma(mean, cov):
    sig2 = np.log(1 + cov**2)
    return np.log(mean) - sig2 / 2, np.sqrt(sig2)

def positive_normal(rng, mean, sd, n):
    x = rng.normal(mean, sd, n)
    bad = x <= 0
    while np.any(bad):
        x[bad] = rng.normal(mean, sd, int(bad.sum()))
        bad = x <= 0
    return x

def main():
    rng = np.random.default_rng(SEED)
    qmu, qsig = lognormal_mu_sigma(Q_MEAN, Q_COV)
    dmu, dsig = lognormal_mu_sigma(D_MEAN, D_COV)
    q = rng.lognormal(qmu, qsig, N)
    discrepancy = rng.lognormal(dmu, dsig, N)
    out = []
    for label, (km, ks) in POST.items():
        k = positive_normal(rng, km, ks, N)
        delta = DELTA_REF_MM * q * discrepancy / k
        for limit_name, limit in LIMITS.items():
            fail = delta > limit
            pf = float(fail.mean())
            se = float(np.sqrt(max(pf * (1 - pf), 0) / N))
            beta = float(-__import__('scipy').special.ndtri(pf)) if pf > 0 else ""
            beta_lower = float(-__import__('scipy').special.ndtri(min(3 / N, 0.499999))) if pf == 0 else ""
            out.append({"inference": label, "limit_scenario": limit_name,
                        "limit_mm": limit, "samples": N, "failures": int(fail.sum()),
                        "pf_estimate": pf, "pf_mc_se": se, "beta_equivalent": beta,
                        "zero_failure_beta_95pct_lower_bound": beta_lower,
                        "synthetic_only": True})
    dest = Path(__file__).resolve().parents[2] / "results/reliability_analysis/synthetic_sls_reliability.csv"
    with dest.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
    print(f"Wrote {len(out)} rows to {dest}")
    for r in out:
        print(r["inference"], r["limit_scenario"], f"Pf={r['pf_estimate']:.6g}", f"beta={r['beta_equivalent'] if r['beta_equivalent'] != '' else 'zero events'}")

if __name__ == "__main__":
    main()
