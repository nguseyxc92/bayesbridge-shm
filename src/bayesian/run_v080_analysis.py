
from pathlib import Path
import csv, sys
import numpy as np
from bayesian_grid_model import *
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"results"
def write(path,rows):
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 yd,ye=generate_data()
 write(OUT/"data_fusion"/"synthetic_observations_v080.csv",[
  {"load_kN":float(p),"deflection_mm":float(d),"strain_microstrain":float(e),"synthetic_only":True}
  for p,d,e in zip(LOADS,yd,ye)])
 modes=("deflection_only","strain_only","fused")
 posts={m:fit(yd,ye,m) for m in modes}
 rows=[]
 for m,p in posts.items():
  for par,grid,w in [("k",p.k_grid,p.marginal_k()),("g",p.g_grid,p.marginal_g())]:
   rows.append({"analysis":m,"parameter":par,**weighted_stats(grid,w),"synthetic_only":True})
 write(OUT/"data_fusion"/"posterior_marginal_summary.csv",rows)
 # Predictive checks
 pp=[]
 for m,p in posts.items():
  chk=posterior_predictive(p,yd,ye)
  for ch in ("delta","strain"):
   pp.append({"analysis":m,"channel":ch,"observed_values":";".join(f"{x:.8g}" for x in (yd if ch=="delta" else ye)),
    "predictive_means":";".join(f"{x:.8g}" for x in chk[ch+"_predictive_mean"]),
    "predictive_sds":";".join(f"{x:.8g}" for x in chk[ch+"_predictive_sd"]),
    "posterior_predictive_two_sided_tail_p":";".join(f"{x:.8g}" for x in chk[ch+"_tail_p"]),"synthetic_only":True})
 write(OUT/"posterior_predictive"/"posterior_predictive_checks.csv",pp)
 # Prior sensitivity: exact prior used in model, change k and g prior scales individually.
 pr=[]
 for gsd in (.02,.05,.10,.20):
  p=fit(yd,ye,"fused",g_prior=(1.,gsd))
  pr.append({"sensitivity":"gain_prior_sd","value":gsd,**weighted_stats(p.g_grid,p.marginal_g()),"k_mean":weighted_stats(p.k_grid,p.marginal_k())["mean"],"synthetic_only":True})
 for ksd in (.15,.25,.40):
  p=fit(yd,ye,"fused",k_prior=(1.,ksd))
  pr.append({"sensitivity":"stiffness_prior_sd","value":ksd,**weighted_stats(p.k_grid,p.marginal_k()),"k_mean":weighted_stats(p.k_grid,p.marginal_k())["mean"],"synthetic_only":True})
 write(OUT/"prior_sensitivity"/"bayesian_prior_sensitivity_v080.csv",pr)
 # Noise sensitivity
 nr=[]
 for cv in (.01,.03,.05,.10):
  for m in modes:
   p=fit(yd,ye,m,cv_delta=cv,cv_strain=cv)
   nr.append({"noise_cv_assumed":cv,"analysis":m,"k_mean":weighted_stats(p.k_grid,p.marginal_k())["mean"],"k_sd":weighted_stats(p.k_grid,p.marginal_k())["sd"],"g_sd":weighted_stats(p.g_grid,p.marginal_g())["sd"],"synthetic_only":True})
 write(OUT/"measurement_noise_sensitivity"/"noise_sensitivity_v080.csv",nr)
 # rho and model discrepancy sensitivity
 cr=[]
 for rho in (0.,.5,.9):
  for disc in (0.,.02,.05):
   p=fit(yd,ye,"fused",rho=rho,discrepancy_cv=disc)
   ks=weighted_stats(p.k_grid,p.marginal_k()); gs=weighted_stats(p.g_grid,p.marginal_g())
   cr.append({"rho_assumed":rho,"discrepancy_cv":disc,"k_mean":ks["mean"],"k_sd":ks["sd"],"g_mean":gs["mean"],"g_sd":gs["sd"],"synthetic_only":True})
 write(OUT/"prior_sensitivity"/"correlation_discrepancy_v080.csv",cr)
 # Reliability: propagate posterior draws, not Gaussian summaries.
 sys.path.insert(0,str(ROOT/"src"/"reliability"))
 from reliability_grid_propagation import reliability
 rr=[]
 for label,p in [("prior",None)]+list(posts.items()):
  for lim in ("L_over_500","L_over_800","L_over_1000"):
   rr.append(reliability(label,p,lim))
 write(OUT/"reliability_analysis"/"posterior_propagated_synthetic_reliability_v080.csv",rr)
 # Simulation-based parameter recovery with known truth, repeated synthetic data.
 sr=[]
 for seed in range(650140,650160):
  yd0,ye0=generate_data(seed=seed)
  p=fit(yd0,ye0,"fused")
  ks=weighted_stats(p.k_grid,p.marginal_k());gs=weighted_stats(p.g_grid,p.marginal_g())
  sr.append({"replicate_seed":seed,"k_truth":.8,"g_truth":1.03,"k_posterior_mean":ks["mean"],"g_posterior_mean":gs["mean"],"k_95_covers_truth":ks["q025"]<=.8<=ks["q975"],"g_95_covers_truth":gs["q025"]<=1.03<=gs["q975"],"synthetic_only":True})
 write(OUT/"simulation_validation"/"simulation_based_recovery_v080.csv",sr)
 print("Generated v0.8.0 synthetic analyses.")
 for r in rows: print(r)
if __name__=="__main__":main()
