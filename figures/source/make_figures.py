"""Regenerate the six final v1.0.0 candidate figures from unchanged v0.8.0 repository CSVs.
Run from the repository root:
    python figures/source/make_figures.py
Outputs: PNG (400 dpi) and PDF in figures/exports.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "figures" / "exports"
OUT.mkdir(parents=True, exist_ok=True)

def export(fig, stem):
    fig.tight_layout()
    fig.savefig(OUT / f"{stem}.png", dpi=400, bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)

fusion = pd.read_csv(ROOT/"results/data_fusion/posterior_marginal_summary.csv")
noise = pd.read_csv(ROOT/"results/measurement_noise_sensitivity/noise_sensitivity_v080.csv")
corr = pd.read_csv(ROOT/"results/prior_sensitivity/correlation_discrepancy_v080.csv")
rel = pd.read_csv(ROOT/"results/reliability_analysis/posterior_propagated_synthetic_reliability_v080.csv")
ppc = pd.read_csv(ROOT/"results/posterior_predictive/posterior_predictive_checks.csv")
t1 = pd.read_csv(ROOT/"results/structural_response/t1_trilinear_load_deflection_reconstruction.csv")
tab10 = pd.read_csv(ROOT/"data/published/alveo_vecchio_table10_t1.csv")

# Fig. 1: published T1 deflection values and the published-parameter reconstruction.
pub = tab10[tab10.measurement.eq("deflection")].copy()
fig, ax = plt.subplots(figsize=(6.3,4.2))
ax.plot(t1.total_applied_load_kN, t1.t1_model_deflection_magnitude_mm, "-", label="Reduced-order trilinear reconstruction")
ax.scatter(pub.total_applied_load_kN, pub.temperature_compensated.abs(), label="Published T1 TC observations (Table 10)")
ax.set(xlabel="Total applied test load (kN)", ylabel="Downward deflection magnitude (mm)", title="T1 load–deflection response")
ax.legend(frameon=False)
export(fig,"fig01_t1_published_reconstruction")

# Fig. 2: marginal posterior means and 95% intervals.
fig, ax = plt.subplots(figsize=(6.3,4.2))
modes=["deflection_only","strain_only","fused"]
labels=["Deflection only","Strain only","Combined"]
for j,par in enumerate(["k","g"]):
    sub=fusion[fusion.parameter.eq(par)].set_index("analysis").loc[modes]
    x=np.arange(3)+j*0.12
    means=sub["mean"].to_numpy()
    ax.errorbar(x,means,yerr=[means-sub.q025.to_numpy(),sub.q975.to_numpy()-means],
                fmt="o",capsize=4,label=f"{par}: 95% marginal interval")
ax.set_xticks(np.arange(3)+0.06,labels)
ax.set(ylabel="Dimensionless parameter value",title="Synthetic posterior marginal summaries")
ax.legend(frameon=False,fontsize=8)
export(fig,"fig02_fusion_posterior_intervals")

# Fig. 3: assumed measurement noise.
fig,ax=plt.subplots(figsize=(6.3,4.2))
for mode,label in zip(modes,labels):
    s=noise[noise.analysis.eq(mode)]
    ax.plot(100*s.noise_cv_assumed,s.k_sd,marker="o",label=label)
ax.set(xlabel="Assumed measurement coefficient of variation (%)",ylabel="Posterior SD of stiffness scale k",
       title="Sensitivity to assumed measurement noise")
ax.legend(frameon=False)
export(fig,"fig03_noise_sensitivity")

# Fig. 4: correlation and discrepancy sensitivity.
fig,axes=plt.subplots(1,2,figsize=(7.0,3.8))
for disc in [0.0,0.02,0.05]:
    s=corr[corr.discrepancy_cv.eq(disc)]
    axes[0].plot(s.rho_assumed,s.k_sd,marker="o",label=f"discrepancy CV={disc:.0%}")
    axes[1].plot(s.rho_assumed,s.g_sd,marker="o",label=f"discrepancy CV={disc:.0%}")
axes[0].set(xlabel="Assumed cross-channel correlation ρ",ylabel="Posterior SD(k)",title="Stiffness uncertainty")
axes[1].set(xlabel="Assumed cross-channel correlation ρ",ylabel="Posterior SD(g)",title="Gain uncertainty")
axes[1].legend(frameon=False,fontsize=7)
fig.suptitle("Correlation and model-discrepancy sensitivity")
export(fig,"fig04_correlation_discrepancy")

# Fig. 5: combined posterior reliability scenarios. Zero is shown with an upper-bound marker.
f=rel[rel.inference.eq("fused")].copy()
fig,ax=plt.subplots(figsize=(6.3,4.2))
vals=f.pf_estimate.to_numpy()
plotvals=np.where(vals==0, f.zero_failure_pf_95pct_upper.to_numpy(), vals)
ax.bar(["L/500","L/800","L/1000"],plotvals)
ax.set_yscale("log")
ax.set(ylabel="Failure/exceedance probability (log scale)",title="Synthetic SLS exceedance: combined posterior")
for i,row in enumerate(f.itertuples()):
    lab=(f"0 observed; 95% upper={row.zero_failure_pf_95pct_upper:.2g}" if row.failures==0 else f"{row.pf_estimate:.4g}")
    ax.text(i,plotvals[i]*1.18,lab,ha="center",fontsize=7)
export(fig,"fig05_synthetic_reliability")

# Fig. 6: fused posterior predictive tail areas by channel and load.
fig,ax=plt.subplots(figsize=(6.3,4.0))
for channel,marker,label in [("delta","o","Deflection"),("strain","s","Strain")]:
    row=ppc[(ppc.analysis.eq("fused"))&(ppc.channel.eq(channel))].iloc[0]
    vals=np.array([float(v) for v in row.posterior_predictive_two_sided_tail_p.split(";")])
    ax.plot([1200,1800,2400],vals,marker=marker,label=label)
ax.axhline(0.05,linestyle="--",linewidth=0.8,label="0.05 reference")
ax.set(xlabel="Synthetic load level (kN)",ylabel="Two-sided posterior predictive tail area",
       ylim=(0,1),title="Posterior predictive diagnostics (fused case)")
ax.legend(frameon=False)
export(fig,"fig06_posterior_predictive")
