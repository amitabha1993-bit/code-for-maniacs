# 491 Bulk File Renamer

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** File automation

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 bulk_file_renamer.py
python3 -m unittest test_bulk_file_renamer.py -v
```

## API

`plan_rename(files,pattern)` {name},{ext},{n},{date} tokens + collision handling; `apply_plan` dry-run
