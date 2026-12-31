# 094 - Load Profile Analyser

Analyses hourly kW profile: energy, peak/off-peak split, peak hour, load factor.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from load_profile_analyser import *  # see load_profile_analyser.py for the function signature
print(analyse_profile([50]*18+[120]*4+[60]*2))
```

Or run the built-in demo:

```bash
python3 load_profile_analyser.py
```

## Example

`analyse_profile([50]*18+[120]*4+[60]*2)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_load_profile_analyser -v
```
