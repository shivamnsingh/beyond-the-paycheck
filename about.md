# Brazil Payroll Loan Delinquency Dataset

## 1. Dataset Overview

This dataset contains monthly delinquency rates for payroll loans (*Crédito Consignado*) in Brazil, published through the Central Bank of Brazil (Banco Central do Brasil – BCB) Statistical Time Series Database (SGS).

It covers four borrower categories:

- Private-sector employees
- Public-sector employees
- INSS beneficiaries
- Total payroll-loan market

Each borrower category has two delinquency indicators based on the duration of overdue payments:

- **15–90 days:** Short-term delinquency.
- **90+ days:** Long-term delinquency.

The dataset is intended to support historical trend analysis, borrower-category comparisons, and an investigation of changes in private-sector payroll-loan delinquency following the introduction of the new payroll-loan scheme in March 2025.

## 2. Dataset Characteristics

| Attribute | Description |
|---|---|
| Country | Brazil |
| Source | Central Bank of Brazil (BCB) |
| Database | SGS – Time Series Management System |
| Data frequency | Monthly |
| Start date | 2011-03-01 |
| End date | 2026-10-01 |
| Number of observations | 188 per series |
| Number of indicators | 8 |
| Total observations | 1,504 |
| Missing values | 0 reported |
| Duplicate dates | 0 reported |
| Measurement | Delinquency rate (%) |

**Note:** The total of 1,504 represents 188 monthly observations across eight indicators.

## 3. Variable Dictionary

The dataset contains eight BCB statistical series.

### A. Short-term delinquency (15–90 days)

These indicators measure the delinquency rate associated with payments overdue within the 15–90-day interval.

| Series ID | Variable | Borrower Category | Description |
|---|---|---|---|
| 21037 | private_15_90 | Private sector | Delinquency rate for private-sector payroll loans |
| 21038 | public_15_90 | Public sector | Delinquency rate for public-sector payroll loans |
| 21039 | inss_15_90 | INSS | Delinquency rate for INSS payroll loans |
| 21040 | total_payroll_15_90 | Total | Aggregate payroll-loan delinquency rate |

### B. Long-term delinquency (90+ days)

These indicators measure the delinquency rate associated with payments overdue for 90 days or more.

| Series ID | Variable | Borrower Category | Description |
|---|---|---|---|
| 21116 | private_90_plus | Private sector | Delinquency rate for private-sector payroll loans |
| 21117 | public_90_plus | Public sector | Delinquency rate for public-sector payroll loans |
| 21118 | inss_90_plus | INSS | Delinquency rate for INSS payroll loans |
| 21119 | total_payroll_90_plus | Total | Aggregate payroll-loan delinquency rate |

## 4. Borrower Category Definitions

| Category | Description |
|---|---|
| Private | Employees working in Brazil's private sector who access payroll-deducted loans. |
| Public | Employees working in the public sector who access payroll-deducted loans. |
| INSS | Beneficiaries of Brazil's National Social Security Institute, including retirees and pensioners. |
| Total payroll | Aggregate payroll-loan market represented by the corresponding BCB statistical series. |

## 5. Sample Data

The following table shows the first two observations in the dataset.

| Date | 21037 | 21038 | 21039 | 21040 | 21116 | 21117 | 21118 | 21119 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2011-03-01 | 5.75 | 5.21 | 1.79 | 4.23 | 4.74 | 2.97 | 1.66 | 2.73 |
| 2011-04-01 | 6.38 | 4.71 | 1.75 | 3.97 | 4.74 | 2.98 | 1.63 | 2.73 |

All values are interpreted as percentages, subject to confirmation against the original BCB series metadata.

## 6. Data Structure

The original dataset uses a wide format.

- Each row represents one monthly observation.
- The `data` column represents the observation date.
- The remaining eight columns represent individual BCB statistical series.

Example:

```text
data        21037  21038  21039  21040  21116  21117  21118  21119
2011-03-01  5.75   5.21   1.79   4.23   4.74   2.97   1.66   2.73
2011-04-01  6.38   4.71   1.75   3.97   4.74   2.98   1.63   2.73
```

For statistical analysis and visualization, the dataset can also be transformed into a long format with four columns:

| Column | Description |
|---|---|
| date | Monthly observation date |
| borrower_type | Private, public, INSS, or total |
| delinquency_type | 15–90 days or 90+ days |
| rate | Observed delinquency rate |

## 7. Research Context

The primary research objective is to investigate whether private-sector payroll-loan delinquency differs from other borrower categories and whether its behaviour changed following the introduction of Brazil's new private-sector payroll-loan scheme in March 2025.

The dataset supports the following research dimensions:

1. **Historical trends:** Examine how payroll-loan delinquency has evolved between March 2011 and October 2026.
2. **Borrower comparison:** Compare delinquency rates across private-sector employees, public-sector employees, and INSS beneficiaries.
3. **Delinquency severity:** Examine differences between 15–90-day and 90+ day delinquency.
4. **Policy-period analysis:** Investigate changes before and after March 2025.
5. **Accounting-rule considerations:** Account for the January 2025 accounting-rule changes when interpreting observed movements in delinquency.

## 8. Important Considerations and Limitations

- The dataset contains aggregate delinquency indicators, not individual borrower-level records.
- The series should not be interpreted as the number of borrowers defaulting or the monetary value of overdue loans.
- The January 2025 accounting-rule changes may affect the comparability of delinquency measurements over time.
- The introduction of the new payroll-loan scheme in March 2025 does not automatically establish a causal relationship with subsequent delinquency movements.
- The latest observation in this dataset is October 2026; it does not contain November or December 2026 observations.
- The exact statistical definitions, denominators, and coverage of each BCB series should be checked against the official metadata before drawing conclusions.

## 9. Potential Analytical Methods

The dataset can be used for:

- Exploratory Data Analysis (EDA)
- Time-series visualization
- Year-over-year and month-over-month comparisons
- Borrower-category comparisons
- Interrupted Time Series Analysis (ITSA)
- Regression analysis
- Structural break analysis
- Sensitivity and robustness checks

## 10. Data Source

**Primary source:** Banco Central do Brasil (BCB)

**Database:** Sistema Gerenciador de Séries Temporais (SGS)

Official website: https://www.bcb.gov.br/

SGS time-series database: https://www3.bcb.gov.br/sgspub/

Series IDs: 21037, 21038, 21039, 21040, 21116, 21117, 21118, and 21119.

---

**Dataset name:** Brazil Payroll Loan Delinquency

**Coverage:** March 2011 – October 2026

**Frequency:** Monthly

**Source:** Central Bank of Brazil (BCB)