# 500 Semantic Cache

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Chat / RAG

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 semantic_cache.py
python3 -m unittest test_semantic_cache.py -v
```

## API

`SemanticCache(threshold,ttl).get(query)`, `.put(query,answer)`, `.stats()` near-duplicate query reuse
