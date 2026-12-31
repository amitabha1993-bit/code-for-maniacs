# 164 - Tender Eligibility Checker

Checks turnover, experience, licence and similar-work criteria against tender requirements.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from tender_eligibility_checker import *  # see tender_eligibility_checker.py for the function signature
print(eligibility(8000000, 5000000, 6, 3, True, 2))
```

Or run the built-in demo:

```bash
python3 tender_eligibility_checker.py
```

## Example

`eligibility(8000000, 5000000, 6, 3, True, 2)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_tender_eligibility_checker -v
```
