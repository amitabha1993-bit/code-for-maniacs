# 442 BPE Tokenizer

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Text / NLP

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 bpe_tokenizer.py
python3 -m unittest test_bpe_tokenizer.py -v
```

## API

`BPETokenizer().train(text,vocab_size)`, `.encode(text)`, `.decode(ids)` byte-pair merges
