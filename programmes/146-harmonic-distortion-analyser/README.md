# 146 - Harmonic Distortion Analyser

THD and individual harmonic % from harmonic current spectrum vs IEEE 519 style limits.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from harmonic_distortion_analyser import *  # see harmonic_distortion_analyser.py for the function signature
print(harmonic_analysis(100, {3:15,5:20,7:11}))
```

Or run the built-in demo:

```bash
python3 harmonic_distortion_analyser.py
```

## Example

`harmonic_analysis(100, {3:15,5:20,7:11})` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_harmonic_distortion_analyser -v
```
