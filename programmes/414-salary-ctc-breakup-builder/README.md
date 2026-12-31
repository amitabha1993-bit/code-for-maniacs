# 414 Salary CTC Breakup Builder

Splits annual CTC into basic (40%), HRA (50% of basic), employer PF, gratuity accrual and special allowance balancing figure.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/414-salary-ctc-breakup-builder
python3 -c "import salary_ctc_breakup_builder; help(salary_ctc_breakup_builder)"
```

## Test

```bash
python3 -m unittest test_salary_ctc_breakup_builder -v
```
