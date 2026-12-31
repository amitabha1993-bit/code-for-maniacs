# 386 Debit Note Adjuster

Applies a debit note (under-billing / price escalation) to an invoice: additional taxable value, GST and revised payable.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/386-debit-note-adjuster
python3 -c "import debit_note_adjuster; help(debit_note_adjuster)"
```

## Test

```bash
python3 -m unittest test_debit_note_adjuster -v
```
