# 423 Bagged Stumps Ensemble

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** ML ensembles

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 bagged_stumps_ensemble.py
python3 -m unittest test_bagged_stumps_ensemble.py -v
```

## API

`BaggedStumps(n,seed).fit(X,y).predict(X)` — bootstrap stumps, majority vote
