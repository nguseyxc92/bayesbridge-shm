# Data dictionary: alveo_vecchio_table10_T1.csv

Source: Tonelli et al. (2023), Table 10, p. 889, DOI 10.1007/s13349-022-00633-w.

- phase: published load-test phase identifier.
- total_applied_load_kN: total bridge-span applied load stated by the authors.
- measurement: measurement type.
- location: sensor/measurement location as reported.
- unit: original unit.
- non_temperature_compensated: published NC value, retaining source sign.
- temperature_compensated: published TC value, retaining source sign.
- source_table, source_page, source_doi: provenance.

The three load phases are not independent repeated samples from a stationary process. They represent different load levels and include nonlinear response as cracking develops. Do not treat them as interchangeable replicates for estimating a single Gaussian noise variance.
