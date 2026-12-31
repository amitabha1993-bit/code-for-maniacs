# 385 Credit Note Adjuster

Applies a credit note (goods return / rate difference) to an invoice: net payable and GST reversal at the original rate.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/385-credit-note-adjuster
python3 -c "import credit_note_adjuster; help(credit_note_adjuster)"
```

## Test

```bash
python3 -m unittest test_credit_note_adjuster -v
```
