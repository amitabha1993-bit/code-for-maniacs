# 127 - VFD Energy Savings (Affinity Laws)

Fan/pump power by cube law at reduced speed; annual saving vs damper/throttle control.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from vfd_energy_savings import *  # see vfd_energy_savings.py for the function signature
print(vfd_savings(45, 0.8))
```

Or run the built-in demo:

```bash
python3 vfd_energy_savings.py
```

## Example

`vfd_savings(45, 0.8)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_vfd_energy_savings -v
```
