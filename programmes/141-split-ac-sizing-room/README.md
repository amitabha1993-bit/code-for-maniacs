# 141 - Split AC Room Sizing

Cooling load estimate (BTU/TR) from room area, occupants, equipment and sun exposure.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from split_ac_sizing_room import *  # see split_ac_sizing_room.py for the function signature
print(ac_sizing(180, occupants=3, sunny=True))
```

Or run the built-in demo:

```bash
python3 split_ac_sizing_room.py
```

## Example

`ac_sizing(180, occupants=3, sunny=True)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_split_ac_sizing_room -v
```
