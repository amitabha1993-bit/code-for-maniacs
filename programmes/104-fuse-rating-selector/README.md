# 104 - Fuse Rating Selector

Selects HRC fuse rating >= 1.25x load current (motor) or >= load (general) from standard sizes.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from fuse_rating_selector import *  # see fuse_rating_selector.py for the function signature
print(select_fuse(45, motor=True))
```

Or run the built-in demo:

```bash
python3 fuse_rating_selector.py
```

## Example

`select_fuse(45, motor=True)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_fuse_rating_selector -v
```
