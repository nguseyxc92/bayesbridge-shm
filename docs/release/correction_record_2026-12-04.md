# Correction record: 4 December 2026

## Changes made
1. Corrected the manuscript description of the posterior grid. The Python implementation constructs `np.linspace` grids over the original k and g bounds. It is a uniformly spaced grid in k and g, not a logarithmic grid. The manuscript now states this accurately. No Jacobian correction was required or added to the scientific code.
2. Clarified that the reliability multiplier D in the serviceability limit state is distinct from the inference-stage variance-inflation discrepancy used in the likelihood sensitivity analysis.
3. Removed internal author-confirmation placeholders for funding, competing interests, acknowledgements and author contributions from the manuscript. These remain author/portal tasks and are not represented as completed.
4. Regenerated the editable DOCX and PDF from the corrected manuscript. The PDF remains 8 A4 pages.

## Verification
- Automated test suite: 13/13 passed.
- PDF page count: 8.
- PDF text extraction confirms the corrected grid description and discrepancy distinction.
- No changes were made to the synthetic data, model equations, numerical results, or source-code calculations.

## Remaining author-controlled release items
This archive remains a preparation candidate, not an official submission or completed release. Funding, competing-interest declarations, acknowledgements, author-contribution roles where requested, third-party-content declarations, and authenticated METEOR Paper 650 tasks require truthful author confirmation. These cannot be inferred or fabricated.
