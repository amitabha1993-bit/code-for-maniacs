# 148 - Neutral Harmonic Loading Checker

Triplen harmonic neutral current (3rd, 9th...) added to fundamental unbalance; neutral sizing check.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from neutral_harmonic_loading import *  # see neutral_harmonic_loading.py for the function signature
print(neutral_loading(100, 33, 5, neutral_rating_a=120))
```

Or run the built-in demo:

```bash
python3 neutral_harmonic_loading.py
```

## Example

`neutral_loading(100, 33, 5, neutral_rating_a=120)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_neutral_harmonic_loading -v
```
