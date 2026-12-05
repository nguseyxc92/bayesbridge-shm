
"""Grid-based Bayesian inference for explicitly synthetic SHMII-14 experiments.

The published T1 P2 values are response-scale anchors only. All observations
created here are synthetic. Posterior arrays are discrete probability masses;
no Gaussian posterior approximation is used.
"""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from scipy.special import logsumexp

P_REF=2400.0
DELTA_REF=15.91
STRAIN_REF=171.2
A_DELTA=DELTA_REF/P_REF
A_STRAIN=STRAIN_REF/P_REF
LOADS=np.array([1200.,1800.,2400.])
K_BOUNDS=(0.4,1.6)
G_BOUNDS=(0.8,1.2)
K_PRIOR=(1.0,0.25)
G_PRIOR=(1.0,0.05)
SEED=65014
NGRID=301

def normal_logpdf(x,mu,sd):
    if np.any(np.asarray(sd)<=0): raise ValueError("standard deviation must be positive")
    return -0.5*((x-mu)/sd)**2-np.log(sd)-0.5*np.log(2*np.pi)

def truncated_normal_grid(grid,mu,sd):
    if sd<=0 or grid.ndim!=1 or len(grid)<2 or np.any(np.diff(grid)<=0):
        raise ValueError("invalid prior grid or scale")
    lp=normal_logpdf(grid,mu,sd)
    # Discrete grid quadrature mass; uniform grid cell widths cancel after normalization.
    w=np.exp(lp-logsumexp(lp))
    return w

def generate_data(seed=SEED,k_true=.8,g_true=1.03,cv_delta=.03,cv_strain=.03):
    if k_true<=0 or g_true<=0 or cv_delta<=0 or cv_strain<=0: raise ValueError("positive parameters required")
    rng=np.random.default_rng(seed)
    md=A_DELTA*LOADS/k_true
    me=A_STRAIN*LOADS*g_true/k_true
    yd=rng.normal(md,cv_delta*md)
    ye=rng.normal(me,cv_strain*me)
    return yd,ye

@dataclass
class Posterior:
    k_grid: np.ndarray
    g_grid: np.ndarray
    mass: np.ndarray
    log_evidence: float
    def marginal_k(self): return self.mass.sum(axis=1)
    def marginal_g(self): return self.mass.sum(axis=0)

def fit(yd,ye,mode="fused",cv_delta=.03,cv_strain=.03,rho=0.,discrepancy_cv=0.,
        k_prior=K_PRIOR,g_prior=G_PRIOR,ngrid=NGRID):
    if mode not in ("deflection_only","strain_only","fused"): raise ValueError("unknown mode")
    if not (-.999 < rho < .999):
        raise ValueError("rho must lie strictly between -0.999 and 0.999")
    if cv_delta <= 0 or cv_strain <= 0 or discrepancy_cv < 0:
        raise ValueError("noise CVs must be positive and discrepancy CV nonnegative")
    kg=np.linspace(*K_BOUNDS,ngrid); gg=np.linspace(*G_BOUNDS,ngrid)
    kp=truncated_normal_grid(kg,*k_prior); gp=truncated_normal_grid(gg,*g_prior)
    K=kg[:,None]; G=gg[None,:]
    lp=np.log(kp[:,None])+np.log(gp[None,:])
    for j,p in enumerate(LOADS):
        md=A_DELTA*p/K
        me=A_STRAIN*p*G/K
        sd=np.sqrt((cv_delta*md)**2+(discrepancy_cv*md)**2)
        se=np.sqrt((cv_strain*me)**2+(discrepancy_cv*me)**2)
        if mode in ("deflection_only","fused"):
            lp=lp+normal_logpdf(yd[j],md,sd)
        if mode in ("strain_only","fused"):
            if mode=="fused" and rho!=0:
                x=(yd[j]-md)/sd; z=(ye[j]-me)/se
                lp=lp- np.log(2*np.pi)-np.log(sd)-np.log(se)-.5*np.log(1-rho*rho) -(x*x-2*rho*x*z+z*z)/(2*(1-rho*rho))
            else:
                lp=lp+normal_logpdf(ye[j],me,se)
    logz=logsumexp(lp)
    mass=np.exp(lp-logz)
    return Posterior(kg,gg,mass,float(logz))

def weighted_stats(x,w):
    w=w/w.sum(); m=float(np.sum(x*w)); sd=float(np.sqrt(np.sum((x-m)**2*w)))
    c=np.cumsum(w); c/=c[-1]
    return {"mean":m,"sd":sd,"q025":float(np.interp(.025,c,x)),"median":float(np.interp(.5,c,x)),"q975":float(np.interp(.975,c,x))}

def draw_posterior(post,n,seed):
    rng=np.random.default_rng(seed)
    idx=rng.choice(post.mass.size,size=n,p=post.mass.ravel())
    ik,ig=np.unravel_index(idx,post.mass.shape)
    return post.k_grid[ik],post.g_grid[ig]

def posterior_predictive(post,yd,ye,n=20000,seed=65015,cv_delta=.03,cv_strain=.03):
    k,g=draw_posterior(post,n,seed); rng=np.random.default_rng(seed+1)
    preds_d=[]; preds_e=[]
    for p in LOADS:
        md=A_DELTA*p/k; me=A_STRAIN*p*g/k
        preds_d.append(rng.normal(md,cv_delta*md))
        preds_e.append(rng.normal(me,cv_strain*me))
    pd=np.array(preds_d).T; pe=np.array(preds_e).T
    def tail(y,rep):
        upper=np.mean(rep>=np.asarray(y)[None,:],axis=0)
        return 2*np.minimum(upper,1-upper)
    return {"delta_tail_p":tail(yd,pd),"strain_tail_p":tail(ye,pe),
            "delta_predictive_mean":pd.mean(0),"delta_predictive_sd":pd.std(0),
            "strain_predictive_mean":pe.mean(0),"strain_predictive_sd":pe.std(0)}
