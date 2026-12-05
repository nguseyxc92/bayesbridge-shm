# Serviceability criterion evidence review

**Project:** SHMII-14 Paper 650, Alveo Vecchio case study  
**Status:** Decision for research modelling, not a bridge assessment or code-compliance check  
**Date:** 2026-11-30

## 1. Decision

Do not assign a single Eurocode-prescribed vertical deflection limit to the Alveo Vecchio road bridge from the available information. For road bridges, EN 1990 Annex A2, Clause A.2.9.2 (2023 edition text reviewed) states that serviceability requirements and criteria for deformations and vibrations should be specified by the relevant authority or, if absent, agreed for the particular project. This means a generic span ratio cannot be presented as the bridge's governing code limit without the applicable Italian National Annex, authority requirements, project design basis, and relevant load combination.

The current study will therefore use a **scenario-based synthetic serviceability threshold**, explicitly not attributed to the actual bridge or claimed as an Italian code requirement. It will compare several thresholds as a sensitivity study. A single threshold may be selected for the principal numerical illustration only after the manuscript explains its illustrative status and the limitation.

## 2. Evidence and bridge context

The published Alveo Vecchio test span is reported as 32.5 m. The bridge was tested to failure under a controlled ballast loading protocol. The reported 300 mm deflection stopping criterion belongs to that destructive proof/failure test protocol. It is not an operational serviceability criterion and must not be reused as one.

## 3. Scenario values for sensitivity only

For a span length L = 32.5 m, the following values are simple arithmetic translations of span ratios. They are **not normative limits** and are not adopted as code compliance criteria:

| Illustrative ratio | Deflection value | Permitted interpretation |
|---|---:|---|
| L/500 | 65.0 mm | Sensitivity scenario only |
| L/800 | 40.625 mm | Sensitivity scenario only |
| L/1000 | 32.5 mm | Sensitivity scenario only |

These thresholds are selected to explore how the assumed performance requirement affects a synthetic probability of exceedance. They are not claimed to be prescribed by EN 1990, EN 1992, or the Italian National Annex.

## 4. Proposed limit state

For each explicitly defined operational load scenario and threshold delta_lim:

`G_SLS(theta, Q) = delta_lim - delta_max(theta, Q)`

Failure/exceedance event:

`G_SLS <= 0`, equivalently `delta_max >= delta_lim`.

The posterior distribution of model parameters may be propagated into delta_max, but the operational load model must be specified separately. The destructive test's ballast stages are not representative of routine traffic load combinations by themselves.

## 5. Conditions before numerical reliability is approved

1. Identify the applicable Italian National Annex and the bridge owner's/authority's serviceability requirements, if available.
2. Define the operational traffic and permanent-action combination. Do not treat the destructive test ballast total as a routine traffic action.
3. Define whether delta_max is total deflection, incremental live-load deflection, or another response quantity. Keep the definition consistent between model and threshold.
4. Include model discrepancy and parameter uncertainty without double-counting measurement noise.
5. Report results for all three illustrative thresholds, not only the threshold giving the preferred result.
6. Label the resulting probabilities as synthetic scenario results unless bridge-specific operational actions and acceptance criteria are independently documented.

## 6. Source

European Commission Joint Research Centre, Eurocodes, EN 1990:2023, Annex A2, Clause A.2.9.2, Serviceability criteria for road bridges. The clause requires requirements and criteria to be specified by the relevant authority or agreed for the specific project where not otherwise specified. Search-accessible text reviewed at: https://studylib.net/doc/27166516/en-1990-2023---eurocode---basis-of-structural-and-geotech...

For context only, older general-building guidance lists indicative deflection ratios for particular functions (for example damage to non-structural members or appearance). Those generic building criteria are not substituted for road-bridge requirements here.

## 7. Research decision

**Approved:** Use L/500, L/800, and L/1000 only as transparent synthetic sensitivity scenarios in the numerical study.  
**Not approved:** Calling any of them the Alveo Vecchio code limit, serviceability acceptance criterion, or verified bridge requirement.  
**Pending:** Obtain the applicable Italian project/authority criterion and operational traffic model before making bridge-specific reliability claims.
