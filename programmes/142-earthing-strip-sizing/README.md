# 142 - Earthing Strip Sizing Calculator

Earth strip cross-section from fault current and duration (thermal withstand, k factor).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from earthing_strip_sizing import *  # see earthing_strip_sizing.py for the function signature
print(strip_size(10000, 1.0, 'gi'))
```

Or run the built-in demo:

```bash
python3 earthing_strip_sizing.py
```

## Example

`strip_size(10000, 1.0, 'gi')` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_earthing_strip_sizing -v
```
