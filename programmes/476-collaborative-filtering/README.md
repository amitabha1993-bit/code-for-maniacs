# 476 Collaborative Filtering Recommender

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Recommendation

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 collaborative_filtering.py
python3 -m unittest test_collaborative_filtering.py -v
```

## API

`UserCF(ratings).recommend(user,n)`, `.predict(user,item)` user-user cosine
