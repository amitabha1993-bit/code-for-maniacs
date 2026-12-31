# 172 - Electrical Safety Audit Score

Weighted audit score from checklist answers, grade and priority actions.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from electrical_safety_audit_score import *  # see electrical_safety_audit_score.py for the function signature
print(audit_score([('Earthing',20,True),('RCD protection',20,True),('Labelling',10,False),('Fire extinguisher',10,True)]))
```

Or run the built-in demo:

```bash
python3 electrical_safety_audit_score.py
```

## Example

`audit_score([('Earthing',20,True),('RCD protection',20,True),('Labelling',10,False),('Fire extinguisher',10,True)])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_electrical_safety_audit_score -v
```
