# Research memo

# Research Memo

## Question

How do Brazilian payroll-loan delinquency rates differ across private-sector employees, public-sector employees, and INSS beneficiaries, and how did the series behave around the January 2025 accounting-rule change and March 2025 private-sector payroll-loan scheme?

## Findings (calculated from the project dataset)

- The processed data contain 188 monthly observations per indicator from March 2011 through October 2026, with no missing values, duplicate rows, or duplicate dates.
- Private-sector 90+-day delinquency exceeds the public, INSS, and total payroll series in every observed month. The full-sample mean differences are 2.790, 3.217, and 2.706 percentage points, respectively.
- Private-sector 15–90-day delinquency is not consistently above the public-sector series: its mean difference is 0.292 percentage points, the HAC 95% interval is −0.303 to 0.886, and it is higher in 52.7% of months.
- Private-sector 90+-day mean rates are 4.952% before January 2025, 8.015% in January–February 2025, and 7.300% from March 2025 onward. The two-month accounting-only period is too short for stable inference.
- A segmented model estimates January and March shifts and a positive post-March slope change for private 90+ delinquency, but strong residual autocorrelation and heteroskedasticity warrant caution. These coefficients do not identify causal policy effects.

Full calculation tables and plots are in [`notebooks/02_analysis.ipynb`](../notebooks/02_analysis.ipynb).

## Findings (quoted from the Central Bank)

No Central Bank quotations are included in this memo. Consult the official BCB references listed in [`sources.md`](sources.md) for regulatory and series metadata.

## Limitations

The dataset is aggregate and observational. January and March 2025 are closely spaced, there are only two accounting-only months and 20 post-scheme months, and the analysis does not control for all macroeconomic or reporting changes. Model residual autocorrelation and heteroskedasticity weaken inferential confidence. Findings are descriptive associations, not causal effects.

## Recommendations

- Confirm the exact definitions and denominator changes, if any, in the official BCB metadata for all eight series.
- Treat January 2025 as a potential comparability break and avoid attributing post-March changes solely to the new scheme.
- Revisit the time-series model if a longer post-scheme series or a suitable comparison/control series becomes available.
