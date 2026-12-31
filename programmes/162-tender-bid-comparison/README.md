# 162 - Tender Bid Comparison (L1 Finder)

Ranks bids, flags abnormally low/high vs estimate, finds L1 and spread.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from tender_bid_comparison import *  # see tender_bid_comparison.py for the function signature
print(compare_bids({'A':980000,'B':1050000,'C':920000}, 1000000))
```

Or run the built-in demo:

```bash
python3 tender_bid_comparison.py
```

## Example

`compare_bids({'A':980000,'B':1050000,'C':920000}, 1000000)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_tender_bid_comparison -v
```
