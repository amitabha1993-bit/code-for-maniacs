# 466 Chat History Manager

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Chat / RAG

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 chat_history_manager.py
python3 -m unittest test_chat_history_manager.py -v
```

## API

`ChatHistory(max_tokens).add(role,content)`, `.to_messages()`, `.trim()` token-budget trimming keeping system
