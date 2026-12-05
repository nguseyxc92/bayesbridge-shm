# Physics-Based Bayesian Fusion of Heterogeneous Monitoring Data for Reliability Updating of Deteriorating Concrete Bridges

**Paper ID:** SHMII-14 Paper 650

**Authors and affiliations**

1. Neguse Solomon Mekonnen — Polytechnic University of Catalonia, Department of Civil and Environmental Engineering (DECA), Barcelona, Spain. Corresponding author: neguse.solomon.mekonnen@estudiantat.upc.edu
2. Elsa Tareke Shibeshi — Wollo University, Civil Engineering Department, Kombolcha, Ethiopia. Email: tareke121621@gmail.com
3. Wondesen Tsegaye Legesse — Wollo University, Civil Engineering Department, Kombolcha, Ethiopia. Email: wendetsegaye772@gmail.com

## Abstract

Structural health monitoring provides valuable information about the condition of existing bridges. However, translating monitoring measurements into reliable estimates of structural safety remains challenging, particularly when sensor noise and uncertainties in structural models are significant. This study investigates the use of Bayesian data fusion to improve reliability assessment by combining different types of structural response measurements. A numerical framework is developed using a simplified concrete bridge model subjected to controlled loading and simulated deterioration. Synthetic strain and deflection measurements are generated under different levels of measurement uncertainty. Bayesian updating is then applied to estimate uncertain structural parameters using individual measurements and their combinations. The updated parameter distributions are incorporated into a probabilistic limit-state analysis to evaluate structural reliability. The investigation compares the accuracy and uncertainty of reliability estimates obtained from different monitoring configurations, with particular attention to the influence of sensor noise, parameter identifiability, and model uncertainty. By examining both the benefits and limitations of combining monitoring data, the study aims to identify conditions under which additional measurements provide meaningful information for structural safety assessment. The proposed approach offers a reproducible basis for evaluating monitoring strategies and supporting uncertainty-informed decisions for existing bridge infrastructure.

**Keywords:** Bayesian data fusion; structural health monitoring; bridge reliability; model updating; measurement uncertainty; posterior predictive assessment

\n## 1 Introduction\n\nBridge monitoring combines measurements with different physical meanings and error structures. Deflection represents global response; strain is local and can also depend on sensor gain. Fusion can improve parameter identification when channels have complementary sensitivities, but may create false precision if dependence, calibration uncertainty or model discrepancy is ignored. Bayesian updating provides a coherent way to combine prior information and heterogeneous observations while carrying parameter uncertainty into predictions [2–5].

The Alveo Vecchio viaduct is a documented full-scale prestressed-concrete bridge load-test case. Tonelli et al. [1] report extensive monitoring during a controlled test to failure. The inspected C3sx span is reported as unaffected by the 2005 landslide and without corrosion degradation. This study does not attribute corrosion or measured deterioration to that bridge.

The contribution is a reproducible, low-dimensional Bayesian fusion demonstration anchored to published response scales. Published bridge data support a reduced-order response reconstruction; all additional monitoring observations and reliability calculations are synthetic. The results therefore demonstrate conditional information gain and posterior propagation, not a reliability update for the actual viaduct.\n\n## 2 Research objectives and contribution\n\nThe study asks whether deflection and strain provide complementary information about an effective stiffness scale and a strain-channel gain; how prior width, measurement noise, residual correlation and model discrepancy affect inference; whether posterior predictive checks reveal obvious conflict; and how the discrete posterior can be propagated into a limit-state probability without Gaussian moment matching. The contribution is methodological, not a new nonlinear finite-element model, field-calibrated deterioration model, validated traffic model or code-compliance assessment.\n\n## 3 Alveo Vecchio viaduct and published experimental evidence\n\nSelected T1 values are transcribed from Table 10 of Tonelli et al. [1] with units, temperature-compensation status, signs, load phase and provenance retained. Temperature-compensated midspan deflections are −6.287 mm at P1 (1200 kN), −15.91 mm at P2 (2400 kN) and −73.29 mm at P3 (4800 kN); corresponding bottom midspan concrete strains are 53.60, 171.2 and 1436 με. Source signs are retained in the raw data; magnitudes are used only for downward-deflection plots.

Figure 1 compares published T1 observations with a continuous piecewise-linear reconstruction of the source-reported trilinear idealisation. Its slopes are 131.71, 23.82 and 8.40 kN/mm, with transition loads 3800 and 8700 kN. This is a reduced-order reconstruction, not a nonlinear finite-element model or independent validation. The slopes are load–deflection slopes, not flexural rigidity EI. The three load phases are not exchangeable stationary replicates and are not used to estimate synthetic sensor-noise variance.

![Figure 1. Published T1 observations and reduced-order reconstruction](../../figures/exports/fig01_t1_published_reconstruction.png)\n\n## 4 Reduced-order physical response model\n\nThe synthetic parameter vector is θ=(k,g), where k is a dimensionless effective stiffness scale and g a dimensionless strain-channel gain. Published T1 P2 values define response scales P₀=2400 kN, δ₀=15.91 mm and ε₀=171.2 με. Set aδ=δ₀/P₀ and aε=ε₀/P₀; at synthetic load Pj, μδ,j=aδPj/k and με,j=aεPjg/k.

The accepted abstract's simulated deterioration is represented only by synthetic k*=0.80 relative to nominal k=1.0. This is a static analyst-defined stiffness-scale reduction, not a time-evolving deterioration law, observed bridge damage or evidence of corrosion.\n\n## 5 Bayesian inference framework\n\nSynthetic observations are generated at P=(1200,1800,2400) kN using k*=0.80, g*=1.03, independent Gaussian errors with 3% coefficient of variation and seed 65014. Priors are independent normalized truncated normals: k~TN[0.4,1.6](1,0.25²) and g~TN[0.8,1.2](1,0.05²). These are analyst assumptions, not bridge-derived distributions.

The heteroscedastic likelihood uses σδ,j=cδμδ,j and σε,j=cεμε,j, with cδ=cε=0.03; Gaussian normalization terms are retained. The baseline assumes independence across channels and load levels. Sensitivity analyses vary assumed cross-channel correlation and add independent variance-inflation discrepancy. Neither is estimated from the published bridge phases.

The model equations are:

\[
a_\delta=\frac{\delta_0}{P_0},\qquad a_\epsilon=\frac{\epsilon_0}{P_0},
\tag{1}
\]
\[
\mu_{\delta,j}=a_\delta P_j/k,\qquad
\mu_{\epsilon,j}=a_\epsilon P_j g/k,
\tag{2}
\]
\[
k\sim TN_{[0.4,1.6]}(1,0.25^2),\qquad g\sim TN_{[0.8,1.2]}(1,0.05^2),
\tag{3}
\]
\[
p(k,g\mid y)\propto p(k)p(g)L(y\mid k,g).
\tag{4}
\]

The posterior p(k,g|y)∝p(k)p(g)L(y|k,g) is evaluated on a 301×301 uniformly spaced grid in the original k and g coordinates and normalized by log-sum-exp. Because the grid spacing is constant in both coordinates, the common cell area cancels in normalization. Marginal summaries use discrete probability masses; no normal approximation is substituted. Posterior predictive replicates draw parameters from the discrete posterior and observations from the assumed likelihood. Tail areas are descriptive diagnostics with limited power for three load levels.\n\n## 6 Heterogeneous monitoring data fusion\n\nDeflection depends on k but not g, so deflection-only inference leaves g at its prior. Strain depends on g/k and alone cannot cleanly separate the parameters. Fusion can use deflection to constrain k and strain to constrain g conditional on k; this benefit depends on the assumed observation model. Table 1 and Fig. 2 show k posterior mean/SD of 0.80825/0.01395 (deflection), 0.77654/0.04018 (strain) and 0.80427/0.01321 (combined). The corresponding g SDs are 0.04997, 0.04933 and 0.02260. Fusion reduces k uncertainty by only about 5.3% relative to deflection alone, but materially reduces uncertainty in g.

![Figure 2. Synthetic posterior marginal means and 95% intervals](../../figures/exports/fig02_fusion_posterior_intervals.png)\n\n## 7 Reliability assessment\n\nThe reliability equations are:
\[
G(k,Q,D)=\delta_{\lim}-\delta_{\max},\qquad
\delta_{\max}=15.91QD/k,
\tag{5}
\]
\[
P_f=P[G(k,Q,D)\leq 0],\qquad
\beta=-\Phi^{-1}(P_f).
\tag{6}
\]
The synthetic serviceability limit state is G(k,Q,D)=δlim−δmax, with δmax=15.91QD/k and Pf=P(G≤0). Here δlim is an illustrative allowable deflection, Q a synthetic operational-load multiplier and D an independent model-discrepancy multiplier. For L=32.5 m, L/500, L/800 and L/1000 correspond to 65.0, 40.625 and 32.5 mm; these are analytical scenarios, not governing code limits. Q is lognormal (mean 1.15, CoV 0.20), D is lognormal (mean 1.0, CoV 0.05), and k,Q,D are assumed mutually independent. The reliability multiplier D is distinct from the inference-stage variance-inflation discrepancy used in the likelihood sensitivity analysis.

For each configuration, k is sampled directly from the discrete prior or joint posterior mass. Each case uses 500,000 Monte Carlo samples. The failure fraction estimates Pf and its binomial standard error; β=−Φ⁻¹(Pf) is reported only for interior estimates. Zero observed failures are reported with a one-sided 95% upper probability bound, not a point β.\n\n## 8 Numerical results and sensitivity analysis\n\nPrior sensitivity (Table 2) shows that widening gain-prior SD from 0.02 to 0.20 changes fused gain posterior SD from 0.01551 to 0.02551 and mean from 1.0202 to 1.0518. Stiffness posterior means remain 0.8052, 0.8043 and 0.8039 for tested prior SDs 0.15, 0.25 and 0.40.

As assumed measurement CoV increases from 1% to 10%, fused k SD increases from 0.00463 to 0.03638 and g SD from 0.00844 to 0.04225 (Fig. 3, Table 2). Under assumed cross-channel correlations ρ=0, 0.5 and 0.9, posterior widths do not change monotonically. At zero discrepancy, increasing ρ from 0 to 0.9 reduces g SD from 0.02260 to 0.00794 for this residual pattern; this is not a general benefit of correlation. Increasing independent discrepancy CoV from 0 to 5% at ρ=0 increases k SD from 0.01321 to 0.02346 and g SD from 0.02260 to 0.03460 (Fig. 4).

![Figure 3. Sensitivity to measurement noise](../../figures/exports/fig03_noise_sensitivity.png)

![Figure 4. Correlation and model-discrepancy sensitivity](../../figures/exports/fig04_correlation_discrepancy.png)

Fused posterior predictive tail areas are 0.346, 0.612 and 0.425 for deflection, and 0.772, 0.218 and 0.594 for strain (Fig. 6). No extreme tail area appears in this one realization. In 20 fixed-seed recovery replicates, both generating values fell within all 20 marginal 95% intervals. This is a recovery smoke test, not a calibrated coverage study.

![Figure 6. Posterior predictive two-sided tail areas](../../figures/exports/fig06_posterior_predictive.png)

For the combined posterior, synthetic exceedance estimates are 0 at L/500 (zero of 500,000; one-sided 95% upper bound 5.99×10⁻⁶), 0.001640 at L/800 (MC SE 5.72×10⁻⁵; β=2.940) and 0.032530 at L/1000 (MC SE 2.51×10⁻⁴; β=1.845). Table 3 and Fig. 5 identify these as combined-posterior outputs, not bridge-specific failure probabilities.

![Figure 5. Synthetic serviceability-exceedance probability](../../figures/exports/fig05_synthetic_reliability.png)\n\n## 9 Discussion\n\nFusion is useful when channels have complementary parameter sensitivities: here deflection constrains k, while strain constrains g/k. It improves g identifiability much more than k because deflection already identifies k relatively well. Sensor count alone does not guarantee information gain. Assumed correlation changes likelihood geometry, and a particular residual pattern can produce narrower marginals; model discrepancy broadens uncertainty. Incorrect covariance or discrepancy assumptions can therefore cause overconfidence.

Reliability propagation preserves the discrete posterior rather than replacing it with a moment-matched distribution. Its probabilities nevertheless depend on synthetic load, discrepancy and serviceability assumptions and do not quantify Alveo Vecchio reliability.\n\n## 10 Limitations\n\nBayesian inference uses no raw synchronized bridge strain/deflection series; published P2 values only set response scales. The forward model is low-dimensional. Gaussian proportional errors, independent baseline channels and independent variance-inflation discrepancy are simplifying assumptions. The 20-replicate recovery exercise cannot establish nominal coverage. No verified operational traffic model, resistance model, governing serviceability criterion or bridge-specific deterioration process is available. No Eurocode or other standards compliance is claimed.\n\n## 11 Conclusions\n\nIn this controlled synthetic experiment, combining deflection and strain reduced stiffness-scale uncertainty only modestly relative to deflection alone, but materially reduced uncertainty in the strain-channel gain. This parameter-specific benefit follows from complementary channel sensitivities. Prior width, assumed noise, correlation and discrepancy influenced the posterior. Synthetic reliability probabilities were obtained by direct propagation of discrete posterior mass, but remain illustrative because load, discrepancy and limits are analyst-defined.

The study provides a reproducible fusion and posterior-propagation workflow, not a field-validated reliability update of a deteriorating bridge. A bridge-specific assessment requires synchronized monitoring, calibration data, an appropriate structural model, operational loading and an applicable project or regulatory limit state.\n
## 12 References

[1] Tonelli, D., Rossi, F., Brighenti, F., Verzobio, A., Bonelli, A., Zonta, D. (2023). Prestressed concrete bridge tested to failure: the Alveo Vecchio viaduct case study. *Journal of Civil Structural Health Monitoring*, 13(4–5), 873–899. https://doi.org/10.1007/s13349-022-00633-w

[2] Beck, J.L., Au, S.-K. (2002). Bayesian updating of structural models and reliability using Markov chain Monte Carlo simulation. *Journal of Engineering Mechanics*, 128(4), 380–391. https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380)

[3] Simoen, E., De Roeck, G., Lombaert, G. (2015). Dealing with uncertainty in model updating for damage assessment: A review. *Mechanical Systems and Signal Processing*, 56–57, 123–149. https://doi.org/10.1016/j.ymssp.2014.11.001

[4] Rocchetta, R., Broggi, M., Huchet, Q., Patelli, E. (2018). On-line Bayesian model updating for structural health monitoring. *Mechanical Systems and Signal Processing*, 103, 174–195. https://doi.org/10.1016/j.ymssp.2017.10.015

[5] Dang, C., Valdebenito, M.A., Faes, M.G.R., Wei, P., Beer, M. (2022). Structural reliability analysis: A Bayesian perspective. *Structural Safety*, 99, Article 102259. https://doi.org/10.1016/j.strusafe.2022.102259


## Declarations

**Data availability:** Selected T1 observations from the published Alveo Vecchio viaduct load-test study are transcribed with appropriate source attribution and provenance. The synthetic observations and numerical results generated in this study are provided as CSV files in the accompanying public GitHub repository, `bayesian-bridge-monitoring-fusion`.

**Code availability:** The Python source code for Bayesian inference, structural response reconstruction, reliability assessment, numerical verification, and figure generation is available in the accompanying public GitHub repository, `bayesian-bridge-monitoring-fusion`.

**Ethics:** This study uses previously published structural monitoring data and synthetic numerical experiments only. No human participants or animal subjects were involved. Ethical approval was therefore not required.
