# 139 - Cooling Tower Approach & Range

Range, approach and effectiveness from hot/cold water and wet-bulb temperatures.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from cooling_tower_approach import *  # see cooling_tower_approach.py for the function signature
print(cooling_tower(37, 32, 28))
```

Or run the built-in demo:

```bash
python3 cooling_tower_approach.py
```

## Example

`cooling_tower(37, 32, 28)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_cooling_tower_approach -v
```
