# 136 - AHU Airflow Calculator

Supply airflow (CFM/CMH) from sensible cooling load and temperature difference.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from hvac_ahu_airflow import *  # see hvac_ahu_airflow.py for the function signature
print(ahu_airflow(35))
```

Or run the built-in demo:

```bash
python3 hvac_ahu_airflow.py
```

## Example

`ahu_airflow(35)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_hvac_ahu_airflow -v
```
