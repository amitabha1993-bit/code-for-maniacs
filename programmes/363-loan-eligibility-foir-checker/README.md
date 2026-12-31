# 363 Loan Eligibility FOIR Checker

Fixed-Obligation-to-Income check: total EMIs vs a maximum FOIR percentage of monthly income, plus max additional EMI headroom.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/363-loan-eligibility-foir-checker
python3 -c "import loan_eligibility_foir_checker; help(loan_eligibility_foir_checker)"
```

## Test

```bash
python3 -m unittest test_loan_eligibility_foir_checker -v
```
