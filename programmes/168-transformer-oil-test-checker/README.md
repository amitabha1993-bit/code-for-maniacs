# 168 - Transformer Oil Test Checker

BDV, moisture and acidity limits by voltage class for transformer oil health.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from transformer_oil_test_checker import *  # see transformer_oil_test_checker.py for the function signature
print(oil_check(55, 18, 0.08))
```

Or run the built-in demo:

```bash
python3 transformer_oil_test_checker.py
```

## Example

`oil_check(55, 18, 0.08)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_transformer_oil_test_checker -v
```
