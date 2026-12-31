# 343 GST E-Invoice Payload Builder

Builds and validates a simplified e-invoice JSON-style payload (seller/buyer GSTIN shape, item totals, GST split) ready for an IRP-style API.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/343-gst-einvoice-payload-builder
python3 -c "import gst_einvoice_payload_builder; help(gst_einvoice_payload_builder)"
```

## Test

```bash
python3 -m unittest test_gst_einvoice_payload_builder -v
```
