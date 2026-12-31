# 484 Cron Expression Parser

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Scheduling / automation

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 cron_expression_parser.py
python3 -m unittest test_cron_expression_parser.py -v
```

## API

`CronExpression(expr).next_after(dt)`, `.matches(dt)`, `describe(expr)`
