# 347 TDS on Salary Estimator

Estimates annual tax on salary using illustrative new-regime slabs (with 4% cess) and the monthly TDS to deduct.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/347-tds-on-salary-estimator
python3 -c "import tds_on_salary_estimator; help(tds_on_salary_estimator)"
```

## Test

```bash
python3 -m unittest test_tds_on_salary_estimator -v
```
