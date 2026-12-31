# 158 - BOQ Switchgear Quantity Estimator

Counts MCCBs/MCBs/contactors from a feeder list grouped by rating.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from boq_switchgear_quantity import *  # see boq_switchgear_quantity.py for the function signature
print(switchgear_boq([(100,2,'MCCB'),(32,12,'MCB'),(100,1,'MCCB')]))
```

Or run the built-in demo:

```bash
python3 boq_switchgear_quantity.py
```

## Example

`switchgear_boq([(100,2,'MCCB'),(32,12,'MCB'),(100,1,'MCCB')])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_boq_switchgear_quantity -v
```
