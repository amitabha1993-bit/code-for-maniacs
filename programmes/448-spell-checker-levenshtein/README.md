# 448 Spell Checker

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Text processing

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 spell_checker_levenshtein.py
python3 -m unittest test_spell_checker_levenshtein.py -v
```

## API

`SpellChecker(vocab).suggest(word)`, `.correct_text(text)` edit-distance candidates
