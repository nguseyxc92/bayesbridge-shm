# T1 trilinear load-deflection reconstruction

Version: 1.0  
Status: source-parameterised reproduction of published idealisation  
Primary source: Tonelli et al. (2023), Fig. 18b, Tables 13 and 14, pp. 891–892.

## Purpose

Reproduce the published T1 trilinear idealised flexural response as a continuous piecewise-linear relation between total applied test load and deflection magnitude. This is a reduced-order load-deflection model. It is not a reconstruction of the bridge's cross-section, a calculation of Euler-Bernoulli flexural rigidity EI, or a new fit to raw monitoring time histories.

## Source parameters

| Parameter | Value | Source |
|---|---:|---|
| State-I slope, k1 | 131.71 kN/mm | Table 13, T1 |
| State-II slope, k2 | 23.82 kN/mm | Table 13, T1 |
| State-III slope, k3 | 8.40 kN/mm | Table 13, T1 |
| I-II transition load | 3800 kN | Table 14, T1 |
| II-III transition load | 8700 kN | Table 14, T1 |

Figure 18 plots total applied load (vertical axis) against negative measured deflection (horizontal axis). The implementation reports positive downward deflection magnitude and uses the reported k values as segment slopes dP/d(delta).

## Continuous formulation

Let P denote total applied test load in kN and delta the positive downward deflection magnitude in mm.

\[
\delta(P)=
\begin{cases}
P/k_1, & 0\leq P\leq P_{12}\\
P_{12}/k_1+(P-P_{12})/k_2, & P_{12}<P\leq P_{23}\\
P_{12}/k_1+(P_{23}-P_{12})/k_2+(P-P_{23})/k_3, & P>P_{23}
\end{cases}
\]

This construction enforces continuity at both state transitions. It does not impose a discontinuous deflection jump.

## Results at published loading phases

The generated CSV evaluates the model at P1=1200, P2=2400, P3=4800, P4=7200, and the actual P5 stop load=9300 kN. The planned 9600 kN P5 load is not substituted for the actual stop load.

## Critical load-coordinate distinction

The paper's load axis and T1 state-transition loads refer to the total applied test load. The published equal-sharing statement supports a nominal allocation P_total/4 for discussing the load assigned to each girder. Do not divide P by four when evaluating this T1 relation: that would mix per-girder load with a stiffness curve plotted against total applied load.

## Comparison with Table 10

Table 10 reports T1 temperature-compensated midspan deflection magnitudes of 6.287 mm at P1 (1200 kN), 15.91 mm at P2 (2400 kN), and 73.29 mm at P3 (4800 kN). These measurements can be compared descriptively with the trilinear idealisation outputs. They are not independent validation data because the published trilinear idealisation was itself estimated from the observed response, and the source's sign convention is negative for downward deflection while this implementation reports magnitude.

## Evidence boundary

The source describes stage I as elastic from 0 to 3600 kN, while Table 14 reports T1's idealised I-II transition at 3800 kN. The paper also reports the first T1 crack opening at 3300 kN. These distinct reported indicators are retained without reconciliation.

The trilinear slopes are generalised load-deflection slopes in kN/mm. They are not EI, and they cannot be inserted into an Euler-Bernoulli beam equation as EI. Exact cross-section geometry, tendon profile, load footprint, and transverse distribution remain unresolved.

## Reproduction

From the repository root:

```bash
python 05_Source_Code/Structural_Models/t1_trilinear_load_deflection.py
```

Output:
`07_Results/Structural_Response/t1_trilinear_load_deflection_reconstruction.csv`
