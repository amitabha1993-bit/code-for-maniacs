# 159 - BOQ Labour Estimator

Man-days and labour cost from quantities and productivity norms per item.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from boq_labour_estimator import *  # see boq_labour_estimator.py for the function signature
print(labour_boq([('Cable laying (m)',500,50),('DB fixing',12,2)]))
```

Or run the built-in demo:

```bash
python3 boq_labour_estimator.py
```

## Example

`labour_boq([('Cable laying (m)',500,50),('DB fixing',12,2)])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_boq_labour_estimator -v
```
