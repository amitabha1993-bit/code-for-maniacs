# 463 BM25 Retriever

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** RAG / search

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 bm25_retriever.py
python3 -m unittest test_bm25_retriever.py -v
```

## API

`BM25Retriever(k1,b).fit(docs).search(query,top_n)` Okapi BM25 ranking
