# 465 RAG Context Builder

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** RAG / chat

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 rag_context_builder.py
python3 -m unittest test_rag_context_builder.py -v
```

## API

`build_context(chunks,max_chars)` dedupe + citations; `build_rag_prompt(question,chunks)`
