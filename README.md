# What Drives Trip Spending and Travel Choice in India
### Exploratory data analysis of the Domestic Tourism Expenditure Survey (DTES) 2025-26 unit-level data

IT 462 Exploratory Data Analysis, Dhirubhai Ambani University, Autumn 2026. Group B28:
Hari Sharma, Siddh Shah, Sujal Balva, Dev Thakkar.

## Data
Domestic Tourism Expenditure Survey, NSS 80th round (July 2025 to June 2026), MoSPI, Government of India.
Source: https://microdata.gov.in/NADA/index.php/catalog/307

The microdata is **not included** in this repository. Under MoSPI's terms it must be downloaded from the
National Data Archive after registering. Following MoSPI's note for users, results are reported as
averages, medians, shares and model outputs, never as population totals.

## What is in the analysis
- Linking 8 survey level files, removing placeholder rows, one row per trip (138,204 overnight trips)
- Missing-data study (structural zeros, skips by design, undefined codes, MNAR) and imputation comparison
- Univariate and multivariate analysis with survey weights
- PCA and k-means on expenditure shares, feature selection (mutual information, Lasso)
- Regression of log trip spend (OLS, Ridge, Lasso, Random forest, LightGBM, nested cross-validation)
- Classification of travel mode (class weights, SMOTE) and package trips
- Confirmatory tests with effect sizes, Benjamini-Hochberg FDR and a cluster bootstrap

## Main results
| Task | Metric | Score |
|---|---|---|
| Log trip spend, LightGBM + route and district features | Test R² | 0.741 |
| Travel mode (6 classes), LightGBM + route and district features | Test macro F1 | 0.581 (baseline 0.071) |

## Repository layout
```
src/load_data.py, src/codes.py   build clean tables from the raw CSVs
final/DTES_analysis_final.ipynb  full analysis, chapter order matches the report
final/DTES_report_B28.pdf        final project report
figures/                         all charts
results/                         all result tables (CSV, JSON)
requirements.txt
```

## How to run
1. Download the CSV data from the link above into `raw/DTES25_26_CSV/`.
2. `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
3. `python src/load_data.py` (creates `processed/`)
4. Open `final/DTES_analysis_final.ipynb` and run all cells (about 40 minutes).
