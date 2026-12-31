# 478 Matrix Factorization Recommender

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Recommendation

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 matrix_factorization_recommender.py
python3 -m unittest test_matrix_factorization_recommender.py -v
```

## API

`MatrixFactorization(factors).fit(triples).predict(u,i)`, `.recommend(user,items)` SGD + biases
