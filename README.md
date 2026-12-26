# Brazil Payroll-Loan Delinquency Analysis

## Project overview

This project analyzes monthly payroll-loan delinquency rates in Brazil using eight aggregate indicators published by the Banco Central do Brasil (BCB) through its SGS statistical database. The dataset runs from March 2011 through October 2026.

The analysis compares private-sector employees, public-sector employees, INSS beneficiaries, and the total payroll-loan series. It also examines the January 2025 accounting-rule change and the March 2025 introduction of the new private-sector payroll-loan scheme. Results describe associations in aggregate time series; they do not establish that either event caused a change in delinquency.

## Research questions

1. How do private-sector delinquency rates compare with public-sector, INSS, and total payroll rates?
2. Are category differences different for 15–90-day and 90+-day delinquency?
3. Do monthly increases in 15–90-day delinquency tend to precede increases in 90+-day delinquency?
4. How did the series behave around January 2025 and March 2025, accounting for the short interval between the dates?

## Background and motivation

Payroll loans are repaid through payroll deduction or benefit payments. Aggregate delinquency indicators can help describe how overdue-payment rates vary across borrower categories and delinquency durations. In January 2025, a new financial-instrument accounting framework took effect in Brazil. The new private-sector payroll-loan program followed in March 2025. These nearby changes, along with macroeconomic conditions and other concurrent events, complicate interpretation of post-2025 movements.

## Dataset

The raw BCB SGS responses are retained in `data/raw/`; the merged, wide-format data are in `data/processed/credit_delinquency_monthly.csv`. The raw data are not overwritten by the analysis notebook.

| Property | Value |
|---|---|
| Country | Brazil |
| Source | Banco Central do Brasil (BCB), SGS |
| Frequency | Monthly |
| Coverage | March 2011–October 2026 |
| Observations | 188 months per indicator |
| Indicators | 8 |
| Dataset shape | 188 rows × 9 columns, including the date |
| Missing values | 0 |
| Duplicate dates / rows | 0 / 0 |
| Unit | Delinquency rate, percent |

### Data dictionary

| SGS series | Column in raw CSV | Borrower category | Delinquency interval |
|---|---|---|---|
| 21037 | `21037` | Private-sector employees | 15–90 days |
| 21038 | `21038` | Public-sector employees | 15–90 days |
| 21039 | `21039` | INSS beneficiaries | 15–90 days |
| 21040 | `21040` | Total payroll loans | 15–90 days |
| 21116 | `21116` | Private-sector employees | 90+ days |
| 21117 | `21117` | Public-sector employees | 90+ days |
| 21118 | `21118` | INSS beneficiaries | 90+ days |
| 21119 | `21119` | Total payroll loans | 90+ days |

The total payroll series is an aggregate, not an independent borrower group. Rates for the two delinquency intervals should not be added together.

## Methodology

The analysis is implemented in [`notebooks/02_analysis.ipynb`](notebooks/02_analysis.ipynb), with a Markdown heading before each code cell. It performs the following:

- Validates the expected columns, date range, monthly sequence, numeric values, missingness, duplicate rows, and chronological ordering.
- Calculates descriptive statistics, month-over-month changes, and year-over-year changes in percentage points.
- Flags potential outliers with the 1.5×IQR rule for review; no observations are deleted.
- Compares borrower categories, category gaps, and short-/long-term changes.
- Defines separate January 2025 and March 2025 indicators and describes three periods: before January 2025, January–February 2025, and March 2025 onward.
- Fits segmented ordinary least-squares regressions with a linear trend, separate level and slope terms for both dates, calendar-month controls, and Newey–West HAC standard errors with 12 lags.
- Checks residual autocorrelation, heteroskedasticity, and normality, and compares estimates across HAC lag choices.

The category comparisons use paired monthly differences rather than treating each category as an independent sample. Statistical results remain subject to time-series assumptions and the diagnostic limitations below.

## Results from the dataset

### Descriptive and comparative findings

- The private 90+-day series has a full-sample mean of **5.234%**, compared with **2.444%** for public, **2.017%** for INSS, and **2.528%** for total payroll. Private 90+-day delinquency is higher than each of those series in all 188 observed months.
- For 15–90-day delinquency, the private mean is **4.072%** versus **3.781%** for public. The mean paired difference is **0.292 percentage points** (HAC 95% CI **−0.303 to 0.886**, *p* = **0.336**), and private is higher in only **52.7%** of months. It is therefore not consistently higher than public in this bucket.
- The private mean exceeds the INSS mean by **2.693 percentage points** for 15–90 days and **3.217 points** for 90+ days. These are descriptive category differences, not causal effects.
- Public-sector variability is not uniformly the lowest: its standard deviation is **0.926** points for 15–90 days, compared with **0.815** for private and **0.342** for INSS. For 90+ days, public variability is lower at **0.319** points, close to INSS at **0.335**.
- The correlation between a short-term monthly change and the next month’s long-term change is small across categories: **0.146** for private, **−0.056** for public, **0.106** for INSS, and **0.044** for total payroll. This does not show a strong, consistent one-month progression pattern.

### Intervention-period comparisons

There are **166** observations before January 2025, **2** accounting-only observations in January–February 2025, and **20** observations from March 2025 through October 2026.

| Indicator | Pre-Jan 2025 mean | Jan–Feb 2025 mean | Mar 2025 onward mean |
|---|---:|---:|---:|
| Private, 15–90 days | 3.988% | 3.925% | 4.782% |
| Public, 15–90 days | 3.877% | 3.205% | 3.036% |
| INSS, 15–90 days | 1.383% | 1.000% | 1.387% |
| Total, 15–90 days | 3.037% | 2.355% | 2.636% |
| Private, 90+ days | 4.952% | 8.015% | 7.300% |
| Public, 90+ days | 2.423% | 2.340% | 2.632% |
| INSS, 90+ days | 2.030% | 1.650% | 1.945% |
| Total, 90+ days | 2.482% | 2.400% | 2.925% |

The two-month accounting-only average is too short to support a stable standalone comparison. Private 90+-day delinquency reached **10.80%** in October 2026, up **5.65 percentage points** from October 2025.

### Segmented regression: private 90+ days

The model estimates a January 2025 level shift of **+3.298 percentage points** (HAC 95% CI **2.319 to 4.277**, *p* < **0.001**), an additional March 2025 level shift of **−2.754 points** (95% CI **−4.670 to −0.838**, *p* = **0.0048**), and an additional post-March slope change of **+0.346 points per month** (95% CI **0.084 to 0.608**, *p* = **0.0095**). These are model-based associations conditional on the specified trend and month controls, not estimates of policy causality.

Model diagnostics indicate substantial remaining serial dependence: the Durbin–Watson statistic is **0.193**, and Ljung–Box tests at 12 and 24 lags both have *p* < **0.001**. The residual tests also flag heteroskedasticity and non-normality. HAC standard errors account for some dependence in the estimated covariance, but they do not correct model misspecification. Treat the p-values and intervals cautiously.

## Visualizations

The notebook includes historical trends for all eight series, borrower-category comparisons, short- versus long-term delinquency, evolving category gaps, separate intervention-date views, period means, actual versus fitted values, residual diagnostics, and a summary chart of post-March versus pre-January period means.

## Limitations

- The data are aggregate monthly rates, not individual loans or borrower records.
- January and March 2025 are only two months apart; the accounting-only period has two observations.
- There are 20 post-March observations, and the final series value is October 2026.
- The January 2025 accounting framework, macroeconomic conditions, borrower composition, and other events may affect observed rates. The analysis cannot isolate these factors.
- Persistent residual autocorrelation and heteroskedasticity weaken confidence in segmented-model inference.
- IQR flags indicate unusual observations for review, not errors. They remain in the analysis.
- The exact relationship between the accounting changes and the BCB series definitions should be confirmed against the official series metadata.
- A segmented regression with known dates is not, by itself, a causal design or a data-driven structural-break test.

## Recommended project structure

This layout keeps source data, processed data, analysis, and documentation separate. It matches the current repository and is appropriate for publishing this project on GitHub.

```text
beyond-the-paycheck/
├── data/
│   ├── raw/                         # Original BCB SGS JSON responses and manifest
│   └── processed/                   # Merged monthly CSV
├── docs/
│   ├── failed_deduction_framework.md
│   ├── research_memo.md
│   └── sources.md
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_analysis.ipynb            # Main analysis and results
│   └── data_collection.py
├── requirements.txt
├── about.md
└── README.md
```

## Installation

Python 3.13 was used to execute the notebook. From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the notebook

From the repository root, start Jupyter:

```powershell
python -m jupyter notebook
```

Open `notebooks/02_analysis.ipynb` and choose **Run All**. The notebook reads the processed CSV using a relative path and does not change raw data.

To refresh raw data from BCB before analysis, run:

```powershell
python notebooks/data_collection.py
```

The collection script updates the raw responses and manifest. Review those changes before rerunning any step that writes processed data.

## Data sources and references

- BCB SGS API, series 21037, 21038, 21039, 21040, 21116, 21117, 21118, and 21119: `https://api.bcb.gov.br/dados/serie/bcdata.sgs.{series_id}/dados?formato=json`
- BCB SGS portal: <https://www3.bcb.gov.br/sgspub/>
- BCB Resolution CMN 4,966/2021: <https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=4966>
- Brazil Provisional Measure 1,292/2025: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/mpv/mpv1292.htm>
- See [`docs/sources.md`](docs/sources.md) for source notes.
