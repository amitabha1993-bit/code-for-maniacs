# 427 PCA Reducer

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** ML dimensionality

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 pca_reducer.py
python3 -m unittest test_pca_reducer.py -v
```

## API

`PCA(n).fit_transform(X)`, `.explained_variance_ratio_` (power iteration + deflation)
