# 485 Reminder Engine

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Scheduling / productivity

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 reminder_engine.py
python3 -m unittest test_reminder_engine.py -v
```

## API

`ReminderEngine().add(title,at,repeat)`, `.due(now)`, `.snooze(id,minutes)`, `.complete(id)`
