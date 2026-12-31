# 121 - EV Connector Compatibility Checker

Checks vehicle inlet vs charger connector and max achievable power.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from ev_connector_compatibility import *  # see ev_connector_compatibility.py for the function signature
print(compatible('CCS2','CCS2',120,150))
```

Or run the built-in demo:

```bash
python3 ev_connector_compatibility.py
```

## Example

`compatible('CCS2','CCS2',120,150)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_ev_connector_compatibility -v
```
