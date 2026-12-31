# 387 Payment Allocation Engine (FIFO)

Allocates a lump-sum receipt across open invoices oldest-due-first, reporting per-invoice allocation and leftover advance.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/387-payment-allocation-engine
python3 -c "import payment_allocation_engine; help(payment_allocation_engine)"
```

## Test

```bash
python3 -m unittest test_payment_allocation_engine -v
```
