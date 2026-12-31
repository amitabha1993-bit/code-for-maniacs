# 145 - Soil Resistivity (Wenner Method)

Soil resistivity rho = 2*pi*a*R from Wenner four-pin readings, averaged.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from soil_resistivity_wenner import *  # see soil_resistivity_wenner.py for the function signature
print(wenner(2, [4.1, 3.9, 4.3]))
```

Or run the built-in demo:

```bash
python3 soil_resistivity_wenner.py
```

## Example

`wenner(2, [4.1, 3.9, 4.3])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_soil_resistivity_wenner -v
```
