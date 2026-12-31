# 366 Loan Effective Rate Calculator (with fees)

True cost of a loan after processing fees: solves the monthly IRR (bisection) on net disbursed amount vs EMI outflows.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/366-loan-effective-rate-calculator
python3 -c "import loan_effective_rate_calculator; help(loan_effective_rate_calculator)"
```

## Test

```bash
python3 -m unittest test_loan_effective_rate_calculator -v
```
