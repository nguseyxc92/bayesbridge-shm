# Traffic-load model decision 001

Version: 1.0  
Status: methodological decision, not a calibrated operational-load model

## 1. Purpose

Define how traffic actions enter the serviceability reliability model without confusing the 2019 destructive proof-load test with ordinary traffic on the bridge.

## 2. Standards basis

EN 1991-2 defines road-bridge traffic load models. Load Model 1 (LM1) combines a tandem system (TS) and uniformly distributed load (UDL), applied to notional lanes and remaining areas. The characteristic lane values in the first-generation standard are 300/200/100 kN axle loads for lanes 1/2/3 and UDL values 9.0/2.5/2.5 kN/m² respectively. Adjustment factors and National Annex provisions matter. The second-generation EN 1991-2:2023 has also been published; the applicable Italian adoption and National Annex must be checked before claiming a code-compliant assessment.

Sources:
- EN 1991-2:2003, Clause 4.3.2 and Table 4.2 (accessible copy): https://www.phd.eng.br/wp-content/uploads/2015/12/en.1991.2.2003.pdf
- European Commission JRC, Eurocodes worked examples, Chapter 3: https://eurocodes.jrc.ec.europa.eu/sites/default/files/2022-06/Bridge_Design-Eurocodes-Worked_examples-main_only.pdf
- EN 1991-2:2023 overview and LM1 description: https://standards.iteh.ai/catalog/standards/cen/2aa0639b-ff83-40bb-b1ca-e136ba1a053e/en-1991-2-2023

## 3. Decision

LM1 is retained as the code-based reference traffic model for defining a future operational-load scenario. We do not yet convert LM1 into a single total load or a midspan deflection because the following are not sufficiently established in the current repository:

1. the applicable Italian National Annex and adjustment factors for the bridge's route class;
2. the exact carriageway width and notional-lane arrangement for the tested deck;
3. the verified transverse load distribution to the four girders;
4. the influence-line response for the actual LM1 TS and UDL positions;
5. the operational traffic spectrum and load occurrence model needed for probabilistic serviceability assessment.

## 4. Separation of load domains

Three load domains must remain separate in all data and figures:

- **Destructive test load:** published ballast load phases P1-P5, with P5 stopped at 9300 kN. These are experimental test actions, not operational traffic.
- **Code reference traffic:** LM1 actions arranged according to EN 1991-2 and the applicable Italian National Annex. This is a deterministic reference until the bridge geometry and lane arrangement are resolved.
- **Synthetic stochastic traffic:** a clearly labelled scenario used only to test the Bayesian-reliability workflow. Its distribution parameters must be declared as assumptions and subjected to sensitivity analysis. It must not be presented as measured traffic on Alveo Vecchio.

## 5. Interim reliability formulation

For the synthetic serviceability demonstration, retain the response model in normalized form:

`delta_max = delta_ref * eta_Q / k_EI`

where:
- `delta_ref` is a declared reference response from a specified load case;
- `eta_Q` is a dimensionless stochastic traffic-effect multiplier relative to that same load case;
- `k_EI` is the dimensionless effective stiffness scale inferred by the Bayesian observation model.

Then:

`G_SLS = delta_lim - delta_ref * eta_Q / k_EI`

This is a workflow demonstration only until `delta_ref` and the reference traffic/load case are physically linked by a validated structural model. Do not set `delta_ref` equal to a proof-load deflection and call `eta_Q` an operational traffic factor without explicitly stating that this is a synthetic scaling experiment.

## 6. Required evidence before operational reliability claims

- Obtain deck/carriageway geometry and lane layout from drawings or source paper.
- Confirm the applicable Italian National Annex and traffic adjustment factors.
- Build the bridge influence-line or finite-element response model for LM1.
- Verify transverse distribution and load positioning.
- Define the traffic occurrence/distribution model from a defensible source or label it synthetic.
- Validate the response model against published test measurements without using the same measurements for both calibration and independent validation.

## 7. Reporting rule

Until these conditions are met, manuscript results may report synthetic sensitivity studies and experimental response diagnostics. They may not report a code-compliant operational reliability index for the Alveo Vecchio Viaduct.
