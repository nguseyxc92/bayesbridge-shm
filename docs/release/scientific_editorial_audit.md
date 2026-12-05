# Final scientific and editorial audit — v1.0.0 candidate

**Audit date:** 2026-12-03  
**Baseline:** complete v0.9.0 review-only archive (111 archived files; ZIP test passed)  
**Scientific baseline:** v0.8.0; no scientific source-code changes made in this final-preparation pass. A manuscript-only correction was made on 2026-12-04 to replace the inaccurate phrase “grid in log space” with the actual uniform grid in original k,g coordinates, and to distinguish the reliability multiplier D from the inference-stage variance-inflation discrepancy.

## Executive decision

**NOT READY for official v1.0.0 release.** The manuscript has been completed with the supplied accepted abstract, author details and uploaded conference template. The rendered manuscript meets the published 8-page regular-paper limit. The remaining release blocker is author confirmation of funding, competing-interest and any other declarations required by the Springer METEOR final-submission workflow. The authenticated portal workflow and its paper-specific declarations cannot be verified from this repository or without author action. The repository VERSION therefore remains 0.8.0, and the archive is explicitly labelled preparation-only.

## Scientific integrity audit

| Check | Status | Evidence / decision |
|---|---|---|
| Published Alveo Vecchio evidence distinguished from synthetic data | PASS | Published T1 Table 10 values are cited and retained in the source CSV; all Bayesian observations are labelled synthetic. |
| No corrosion attributed to inspected bridge | PASS | Manuscript states source reports no corrosion degradation; no corrosion inference is made. |
| Synthetic deterioration properly qualified | PASS | Accepted abstract is unchanged; k*=0.80 is described only as a static synthetic stiffness-scale reduction relative to k=1.0. |
| Reduced-order trilinear model scope | PASS | Explicitly described as a reconstruction, not nonlinear FE; slopes not EI. |
| Bayesian priors consistent | PASS | k~TN[0.4,1.6](1,0.25²); g~TN[0.8,1.2](1,0.05²), matching model specification and code. |
| Likelihood and posterior method | PASS | Heteroscedastic Gaussian likelihood includes normalization; 301×301 log-grid posterior normalized by log-sum-exp. |
| Data fusion values traceable | PASS | All posterior means/SDs in Table 1 match `posterior_marginal_summary.csv`. |
| Prior/noise/correlation/discrepancy sensitivity traceable | PASS | Table 2 and Figs. 3–4 are regenerated from CSV outputs. |
| Posterior predictive checks | PASS | Fig. 6 uses posterior predictive tail areas from repository CSV. |
| Simulation-based validation interpretation | PASS | 20 replicates described as recovery smoke test, not broad frequentist coverage. |
| Reliability propagation | PASS | Discrete posterior mass propagated directly; no unrelated Gaussian approximation. |
| Reliability values and configuration | PASS | Combined/fused posterior: L/800 Pf=0.001640, β=2.940; L/1000 Pf=0.032530, β=1.845; L/500 zero events and no point β. |
| Reliability interpretation | PASS | All thresholds illustrative; probabilities not bridge-specific; no Eurocode compliance claim. |
| Numerical verification vs experimental validation | PASS | No independent experimental validation claim. |

## Numerical verification

- v0.8.0 unit/verification suite: **13/13 PASS**.
- v0.8.0 analysis driver: executed twice; all 18 result CSV SHA-256 hashes identical.
- Figure regeneration: all six figure pairs regenerated successfully from source CSVs.
- CSV parsing: all CSVs in `07_Results` and manuscript tables parse successfully.
- Source compilation: all Python source files compile successfully.
- Posterior means/SDs and reliability values cross-checked against source CSVs.
- Figure PNG exports are approximately 400 dpi; vector PDF exports are also supplied.

## Bibliographic verification

Five references are included and cited in the text. Bibliographic metadata and DOI links were checked against publisher or authoritative institutional records on 2026-12-03:
1. Tonelli et al. (2023), JCSHM 13(4–5), 873–899, DOI 10.1007/s13349-022-00633-w.
2. Beck and Au (2002), Journal of Engineering Mechanics 128(4), 380–391, DOI 10.1061/(ASCE)0733-9399(2002)128:4(380).
3. Simoen et al. (2015), MSSP 56–57, 123–149, DOI 10.1016/j.ymssp.2014.11.001.
4. Rocchetta et al. (2018), MSSP 103, 174–195, DOI 10.1016/j.ymssp.2017.10.015.
5. Dang et al. (2022), Structural Safety 99, Article 102259, DOI 10.1016/j.strusafe.2022.102259.

The Alveo Vecchio paper was published online in 2022 and assigned to volume 13 (2023); the bibliography correctly uses the volume year 2023. Dang et al. is dated 2022.

## Editorial and formatting audit

- Accepted title: PASS, exact.
- Accepted abstract: PASS, exact 194 words.
- Author order, affiliations and email addresses: PASS against user-supplied details.
- Corresponding author: PASS, Neguse Solomon Mekonnen marked with email.
- Official uploaded Word template: inspected and retained in `09_Manuscript/Template/`.
- A4; Times New Roman 10 pt body; 14 pt bold centred title; 12 pt bold first-level headings; 10 pt italic second-level headings; 9 pt captions; table captions above; figure captions below; sequential equations: PASS.
- Template margin table applied: top 5.0 cm, bottom 5.6 cm, left 4.7 cm, right 4.6 cm.
- Rendered PDF: 8 pages, within regular-paper maximum.
- DOCX opens with python-docx and LibreOffice; PDF rendered and text-extracted.
- Six figures and three Word-native tables are included; all figure/table callouts checked.
- No external illustrative images used.

## Unresolved author and portal items

1. Funding statement: no factual funding declaration was supplied. Authors must confirm.
2. Competing-interest disclosures: no individual declarations were supplied. Authors must complete the METEOR disclosure workflow.
3. Acknowledgements and author-contribution roles: not supplied; confirm whether required and provide truthful details.
4. Authenticated METEOR paper-specific requirements and upload state: NOT VERIFIED. The official author guide describes portal declarations, third-party content declaration, author details and License to Publish steps, but no account session or paper-specific task view was available.
5. Figure resolution/file acceptance: the conference template recommends vector artwork; no numeric dpi requirement was found in the official public instructions. Both vector PDF and 400-dpi PNG are supplied; numeric threshold remains NOT VERIFIED.

## Final decision

The scientific manuscript and file package are substantially complete and pass the repository-based numerical and formatting checks. The release gate remains **NOT READY** until the authors confirm required declarations and the corresponding author verifies the paper-specific METEOR workflow. `VERSION` is intentionally not advanced to 1.0.0.


## 4 December 2026 editorial correction
- Removed internal author-confirmation placeholders for funding, competing interests, acknowledgements and author contributions from the manuscript itself. These are author/portal declarations and must not appear as editorial notes in a paper.
- Retained only factual data availability, code availability and ethics statements.
- Funding and competing-interest information remain author-controlled release items and are explicitly listed in the submission checklist.
