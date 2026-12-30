"""Age Calculator - original, stdlib only."""
from datetime import date
def age(born,today=None):
    today=today or date.today()
    return today.year-born.year-((today.month,today.day)<(born.month,born.day))
