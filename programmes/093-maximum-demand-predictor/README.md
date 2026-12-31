# 093 - Maximum Demand Predictor

Predicts MD from interval kW readings: highest 30-min block average, load factor and MD charge.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from maximum_demand_predictor import *  # see maximum_demand_predictor.py for the function signature
print(predict_md([80,90,120,110,95,85]))
```

Or run the built-in demo:

```bash
python3 maximum_demand_predictor.py
```

## Example

`predict_md([80,90,120,110,95,85])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_maximum_demand_predictor -v
```
