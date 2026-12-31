# 348 TDS Section Rate Lookup

Illustrative TDS rate lookup by section and payee type (194C contractor, 194J professional, 194I rent, 194H commission, 194A interest, 194Q goods).

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/348-tds-section-rate-lookup
python3 -c "import tds_section_rate_lookup; help(tds_section_rate_lookup)"
```

## Test

```bash
python3 -m unittest test_tds_section_rate_lookup -v
```
