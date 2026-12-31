# 160 - BOQ Contingency & Escalation Estimator

Project cost build-up: base + contingency + escalation + GST, with sensitivity range.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from boq_contingency_estimator import *  # see boq_contingency_estimator.py for the function signature
print(project_cost(2500000))
```

Or run the built-in demo:

```bash
python3 boq_contingency_estimator.py
```

## Example

`project_cost(2500000)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_boq_contingency_estimator -v
```
