# 464 Vector Store Cosine

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** RAG / search

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 vector_store_cosine.py
python3 -m unittest test_vector_store_cosine.py -v
```

## API

`VectorStore().add(id,vector,text,meta).search(query_vector,top_n,filter)` in-memory ANN-lite
