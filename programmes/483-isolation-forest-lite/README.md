# 483 Isolation Forest Lite

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** ML anomaly

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 isolation_forest_lite.py
python3 -m unittest test_isolation_forest_lite.py -v
```

## API

`IsolationForestLite(n_trees).fit(X).score_samples(X)`, `.predict(X)` path-length anomaly score
