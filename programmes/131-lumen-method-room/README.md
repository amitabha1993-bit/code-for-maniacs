# 131 - Lumen Method Room Lighting

Number of luminaires by lumen method: N = E*A/(lumens*UF*MF), room index included.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from lumen_method_room import *  # see lumen_method_room.py for the function signature
print(lumen_method(60, 300, 3600, length_m=10, width_m=6))
```

Or run the built-in demo:

```bash
python3 lumen_method_room.py
```

## Example

`lumen_method(60, 300, 3600, length_m=10, width_m=6)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_lumen_method_room -v
```
