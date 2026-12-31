# 417 CRM Lead Score with Recency Decay

Lead score from fit + engagement signals, decayed by days since last activity (half-life model), banded hot/warm/cold.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/417-crm-lead-score-decay
python3 -c "import crm_lead_score_decay; help(crm_lead_score_decay)"
```

## Test

```bash
python3 -m unittest test_crm_lead_score_decay -v
```
