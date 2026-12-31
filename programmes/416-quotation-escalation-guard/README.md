# 416 Quotation Validity & Escalation Guard

Checks whether a quotation is still valid and applies a monthly price-escalation clause after validity expiry, protecting margin.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/416-quotation-escalation-guard
python3 -c "import quotation_escalation_guard; help(quotation_escalation_guard)"
```

## Test

```bash
python3 -m unittest test_quotation_escalation_guard -v
```
