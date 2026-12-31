# 374 NPS Corpus & Pension Estimator

NPS-style estimate: monthly contribution to age 60, corpus split between lump sum and annuity (illustrative), estimated monthly pension.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/374-nps-corpus-estimator
python3 -c "import nps_corpus_estimator; help(nps_corpus_estimator)"
```

## Test

```bash
python3 -m unittest test_nps_corpus_estimator -v
```
