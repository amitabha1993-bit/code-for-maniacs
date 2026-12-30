"""Expense Tracker - original, stdlib only."""
from collections import defaultdict
def total_by_category(rows):
 d=defaultdict(float)
 for c,a in rows: d[c]+=a
 return dict(d)

if __name__=="__main__":
    print("Expense Tracker ready")
