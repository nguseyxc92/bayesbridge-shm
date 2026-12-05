# Phase 5.9: Alveo Vecchio geometry and load reconstruction evidence register

Version: 1.0  
Status: source-derived evidence register, not a complete as-built model  
Primary source: Tonelli et al. (2023), *Journal of Civil Structural Health Monitoring*, 13, 873–899, DOI: 10.1007/s13349-022-00633-w.

## 1. Geometry and support information reported by the source

| Item | Published information | Modelling status |
|---|---|---|
| Tested span | C3sx | Confirmed |
| Span length | 32.5 m | Confirmed |
| Structural system | Simply supported | Confirmed |
| Longitudinal girders | Four prestressed-concrete girders | Confirmed |
| Girder depth | 2.0 m | Confirmed |
| Deck slab thickness | 0.20 m | Confirmed |
| Cross-girders | Five reinforced-concrete cross-girders, equidistant: one central, two at ends, two intermediate | Confirmed qualitatively |
| Bearings | Fixed and free neoprene bearings | Confirmed, exact assignment/details need drawing |
| Tendons | 14 post-tensioned parabolic cables per girder | Confirmed |
| Initial jacking stress | 1250 MPa | Confirmed |
| Steel yield / ultimate strength | 1450 / 1700 MPa | Confirmed |

The source further states that T1 supports a wider slab portion (0.270 m versus 0.240 m for the compared girders), while T4 supports a shorter slab portion with an additional curb. These details affect stiffness and mean that the four girders should not be assumed geometrically identical.

## 2. Published load-test configuration

The authors state that they distributed the applied load equally among the four girders to avoid introducing an assumed transverse load-distribution coefficient.

The ballast unit consisted of a 3 × 4 matrix of steel weights. Each weight measured 2.15 × 1.60 × 0.45 m and weighed 100 kN. The weights were arranged in two layers. The paper describes placement progressively, at approximately one ballast every five minutes.

Published midspan load phases:
- P1: 1200 kN
- P2: 2400 kN
- P3: 4800 kN
- P4: 7200 kN
- P5: planned 9600 kN, stopped at 9300 kN when the stop criterion occurred.

The P4 and P5 operations extended across multiple days. Do not treat the phase labels as instantaneous static load steps without noting the test calendar.

## 3. Defensible load conversion

Because the authors explicitly report equal distribution between four girders, the nominal total load per girder is P_total / 4 for the reported load phases. This is a source-supported allocation, not an independently measured transverse response distribution.

| Phase | Total applied load (kN) | Nominal load per girder (kN) |
|---|---:|---:|
| P1 | 1200 | 300 |
| P2 | 2400 | 600 |
| P3 | 4800 | 1200 |
| P4 | 7200 | 1800 |
| P5 actual stop | 9300 | 2325 |

This conversion does not establish the longitudinal load footprint on an individual girder. The 3 × 4 ballast matrix dimensions and sequence are reported, but a precise girder-specific longitudinal patch representation must be digitised from the source figure or obtained from the authors before it is encoded as actual loading geometry.

## 4. Important response-model evidence

Tonelli et al. report an idealised trilinear flexural stiffness for T1:
- State I, elastic: 131.71 kN/mm
- State II, cracked: 23.82 kN/mm
- State III, post-failure: 8.40 kN/mm

The reported T1 state transitions are:
- State I to II: 3800 kN
- State II to III: 8700 kN

These are source-reported idealised response parameters, not elastic flexural rigidity EI. Do not substitute kN/mm directly for EI in an Euler–Bernoulli beam equation without defining the displacement/load generalised coordinate and load configuration.

The paper separately reports the first T1 crack opening at 3300 kN, while the trilinear state-I to state-II transition is reported at 3800 kN. Preserve both statements. They describe different reported indicators and should not be silently reconciled.

## 5. Missing information before an actual beam reconstruction

The current repository does not contain a fully digitised section definition or a verified longitudinal load-position dataset. The following must remain unresolved until sourced:
- Exact T1 cross-section polygon and flange/web dimensions.
- Exact tendon coordinates and eccentricity profile.
- Concrete modulus and prestress residual stress selection for the chosen structural model.
- Composite slab effective width and cross-girder stiffness details.
- Exact longitudinal coordinates of each ballast footprint for each load phase.
- Whether the analytical idealisation should use a single-girder line model, a grillage, or the authors' reported finite-element representation.

## 6. Modelling decision

Use the published span and support system to verify generic beam mechanics. Use P_total/4 only as the reported nominal per-girder load allocation. Do not claim that a single point load at midspan reproduces the actual ballast footprint. The next valid step is to digitise the figure and/or obtain author-supplied geometry and load coordinates, then compare the analytical response with the published measured deflection curves and the reported T1 trilinear stiffness.

## Reference

Tonelli, D., Rossi, F., Brighenti, F., Verzobio, A., Bonelli, A., & Zonta, D. (2023). Prestressed concrete bridge tested to failure: the Alveo Vecchio viaduct case study. *Journal of Civil Structural Health Monitoring*, 13, 873–899. https://doi.org/10.1007/s13349-022-00633-w
