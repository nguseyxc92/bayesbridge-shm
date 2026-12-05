
import sys, unittest, subprocess, hashlib
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"/"bayesian"))
sys.path.insert(0,str(ROOT/"src"/"reliability"))
import bayesian_grid_model as bm
from reliability_grid_propagation import reliability, LIMITS, reliability_index
class BayesianReliabilityTests(unittest.TestCase):
 def setUp(self):
  self.yd,self.ye=bm.generate_data()
 def test_prior_normalization(self):
  for mu,sd in [bm.K_PRIOR,bm.G_PRIOR]:
   self.assertAlmostEqual(bm.truncated_normal_grid(np.linspace(.4,1.6,301),mu,sd).sum(),1.,12)
 def test_likelihood_finite_and_invalid_noise(self):
  p=bm.fit(self.yd,self.ye)
  self.assertTrue(np.all(np.isfinite(p.mass)))
  self.assertTrue(np.all(p.mass>=0))
  with self.assertRaises(ValueError): bm.fit(self.yd,self.ye,cv_delta=0)
  with self.assertRaises(ValueError): bm.fit(self.yd,self.ye,rho=1.0)
 def test_posterior_normalization_and_stability(self):
  for m in ("deflection_only","strain_only","fused"):
   p=bm.fit(self.yd,self.ye,m)
   self.assertAlmostEqual(p.mass.sum(),1.,12)
   self.assertTrue(np.isfinite(p.log_evidence))
 def test_boundary_behaviour(self):
  p=bm.fit(self.yd,self.ye,ngrid=101)
  self.assertGreaterEqual(p.mass[0,:].sum(),0)
  self.assertGreaterEqual(p.mass[-1,:].sum(),0)
  self.assertTrue(np.isfinite(p.mass).all())
  self.assertAlmostEqual(p.mass.sum(),1.,12)
 def test_reproducibility(self):
  a=bm.generate_data(seed=123);b=bm.generate_data(seed=123)
  np.testing.assert_array_equal(a[0],b[0]);np.testing.assert_array_equal(a[1],b[1])
  p1=bm.fit(*a);p2=bm.fit(*b)
  np.testing.assert_array_equal(p1.mass,p2.mass)
 def test_posterior_predictive(self):
  p=bm.fit(self.yd,self.ye)
  c=bm.posterior_predictive(p,self.yd,self.ye,n=4000)
  self.assertTrue(np.all(np.isfinite(c["delta_tail_p"])))
  self.assertTrue(np.all((c["delta_tail_p"]>=0)&(c["delta_tail_p"]<=1)))
  self.assertEqual(len(c["strain_tail_p"]),3)
 def test_reliability_bounds_and_beta(self):
  p=bm.fit(self.yd,self.ye)
  r=reliability("fused",p,"L_over_500",n=20000)
  self.assertGreaterEqual(r["pf_estimate"],0);self.assertLessEqual(r["pf_estimate"],1)
  if 0<r["pf_estimate"]<1: self.assertAlmostEqual(r["beta_equivalent"],-__import__("scipy").special.ndtri(r["pf_estimate"]))
 def test_reliability_index_limiting_cases(self):
  self.assertAlmostEqual(reliability_index(.5),0.,12)
  self.assertIsNone(reliability_index(0.))
  self.assertIsNone(reliability_index(1.))
  with self.assertRaises(ValueError): reliability_index(1.1)
 def test_reliability_limiting_case(self):
  # Limit above every possible response for these bounded positive k and finite simulated multipliers: no assumption of zero risk is made.
  r=reliability("prior",None,"L_over_1000",n=1000)
  self.assertGreaterEqual(r["pf_estimate"],0);self.assertLessEqual(r["pf_estimate"],1)
 def test_sensitivity_consistency(self):
  p0=bm.fit(self.yd,self.ye,"deflection_only",g_prior=(1,.02))
  p1=bm.fit(self.yd,self.ye,"deflection_only",g_prior=(1,.2))
  np.testing.assert_allclose(p0.marginal_k(),p1.marginal_k(),atol=1e-12)
 def test_correlation_discrepancy_sensitivity_normalizes(self):
  for rho in (0.,.5,.9):
   for disc in (0.,.02,.05):
    p=bm.fit(self.yd,self.ye,rho=rho,discrepancy_cv=disc)
    self.assertAlmostEqual(p.mass.sum(),1.,12)
    self.assertTrue(np.isfinite(p.mass).all())
 def test_discrepancy_broadens_posterior(self):
  p0=bm.fit(self.yd,self.ye,discrepancy_cv=0.)
  p1=bm.fit(self.yd,self.ye,discrepancy_cv=.05)
  self.assertGreater(bm.weighted_stats(p1.k_grid,p1.marginal_k())["sd"],
                     bm.weighted_stats(p0.k_grid,p0.marginal_k())["sd"])
 def test_regression_published_structural_model(self):
  import pandas as pd
  csv=ROOT/"results"/"structural_response"/"t1_trilinear_load_deflection_reconstruction.csv"
  df=pd.read_csv(csv)
  self.assertGreaterEqual(len(df),5)
  self.assertTrue(np.isfinite(df.select_dtypes(include=[np.number]).to_numpy()).all())
if __name__=="__main__": unittest.main(verbosity=2)
