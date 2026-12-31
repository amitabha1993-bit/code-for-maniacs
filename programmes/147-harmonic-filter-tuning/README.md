# 147 - Harmonic Filter Tuning Calculator

Tuned filter capacitor/reactor sizing for a target harmonic order (detuned 4.2/4.7 style).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from harmonic_filter_tuning import *  # see harmonic_filter_tuning.py for the function signature
print(filter_tuning(50))
```

Or run the built-in demo:

```bash
python3 harmonic_filter_tuning.py
```

## Example

`filter_tuning(50)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_harmonic_filter_tuning -v
```
