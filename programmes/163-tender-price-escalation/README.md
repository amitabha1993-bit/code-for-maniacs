# 163 - Tender Price Escalation (PVC Formula)

Price variation adjustment from material/labour indices (standard PVC formula).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from tender_price_escalation import *  # see tender_price_escalation.py for the function signature
print(price_variation(1000000, [(60,120,132),(25,110,121)]))
```

Or run the built-in demo:

```bash
python3 tender_price_escalation.py
```

## Example

`price_variation(1000000, [(60,120,132),(25,110,121)])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_tender_price_escalation -v
```
