# 134 - LED Retrofit Payback Calculator

Saving and payback replacing conventional fittings with LED, incl. maintenance saving.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from led_retrofit_payback import *  # see led_retrofit_payback.py for the function signature
print(led_retrofit(100, 72, 36))
```

Or run the built-in demo:

```bash
python3 led_retrofit_payback.py
```

## Example

`led_retrofit(100, 72, 36)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_led_retrofit_payback -v
```
