# 382 Invoice Number Sequence Generator

Generates sequential invoice numbers with an Indian financial-year (Apr-Mar) segment, e.g. INV/2026-27/0007.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/382-invoice-number-sequence-generator
python3 -c "import invoice_number_sequence_generator; help(invoice_number_sequence_generator)"
```

## Test

```bash
python3 -m unittest test_invoice_number_sequence_generator -v
```
