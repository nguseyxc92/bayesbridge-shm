
"""Synthetic SLS propagation from discrete Bayesian posterior masses."""
from pathlib import Path
import numpy as np
from scipy.special import ndtri
from bayesian_grid_model import draw_posterior, truncated_normal_grid, K_BOUNDS
SPAN_M=32.5
DELTA_REF=15.91
LIMITS={"L_over_500":SPAN_M*1000/500,"L_over_800":SPAN_M*1000/800,"L_over_1000":SPAN_M*1000/1000}
N=500_000
SEED=6502026
def lognormal_params(mean,cov):
 s2=np.log1p(cov**2);return np.log(mean)-s2/2,np.sqrt(s2)
def reliability_index(pf):
 if not 0.0 <= pf <= 1.0: raise ValueError("failure probability must lie in [0,1]")
 return float(-ndtri(pf)) if 0.0 < pf < 1.0 else None

def reliability(label,post,limit_name,n=N):
 rng=np.random.default_rng(SEED+list(LIMITS).index(limit_name))
 if post is None:
  kg=np.linspace(*K_BOUNDS,301); w=truncated_normal_grid(kg,1.,.25)
  k= rng.choice(kg,n,p=w)
 else:
  k,_=draw_posterior(post,n,SEED+list(LIMITS).index(limit_name))
 qmu,qs=lognormal_params(1.15,.20);dmu,ds=lognormal_params(1.,.05)
 q=rng.lognormal(qmu,qs,n);d=rng.lognormal(dmu,ds,n)
 delta=DELTA_REF*q*d/k
 failures=int(np.count_nonzero(delta>LIMITS[limit_name]))
 pf=failures/n; se=np.sqrt(pf*(1-pf)/n)
 beta=reliability_index(pf)
 if beta is None: beta=""
 upper=min(1.,1.-.05**(1/n)) if failures==0 else ""
 return {"inference":label,"limit_scenario":limit_name,"limit_mm":LIMITS[limit_name],"samples":n,"failures":failures,"pf_estimate":pf,"pf_mc_se":se,"beta_equivalent":beta,"zero_failure_pf_95pct_upper":upper,"synthetic_only":True}
