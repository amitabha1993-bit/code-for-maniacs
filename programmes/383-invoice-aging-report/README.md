# 383 Invoice Aging Report

Buckets outstanding invoices into current / 1-30 / 31-60 / 61-90 / 90+ days overdue as of a report date, with totals and counts.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/383-invoice-aging-report
python3 -c "import invoice_aging_report; help(invoice_aging_report)"
```

## Test

```bash
python3 -m unittest test_invoice_aging_report -v
```
