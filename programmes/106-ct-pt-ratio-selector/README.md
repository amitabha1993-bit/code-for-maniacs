# 106 - CT / PT Ratio Selector

Picks CT primary >= 1.25x load from standard sizes; PT ratio for metering voltage.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from ct_pt_ratio_selector import *  # see ct_pt_ratio_selector.py for the function signature
print(select_ct_pt(320, 11))
```

Or run the built-in demo:

```bash
python3 ct_pt_ratio_selector.py
```

## Example

`select_ct_pt(320, 11)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_ct_pt_ratio_selector -v
```
