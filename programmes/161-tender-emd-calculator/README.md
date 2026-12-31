# 161 - Tender EMD & Security Deposit Calculator

EMD (with MSME exemption), performance security and retention from contract value.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from tender_emd_calculator import *  # see tender_emd_calculator.py for the function signature
print(emd(4500000))
```

Or run the built-in demo:

```bash
python3 tender_emd_calculator.py
```

## Example

`emd(4500000)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_tender_emd_calculator -v
```
