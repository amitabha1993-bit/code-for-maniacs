# 469 Few-Shot Prompt Builder

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Prompt tools

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 few_shot_prompt_builder.py
python3 -m unittest test_few_shot_prompt_builder.py -v
```

## API

`FewShotPrompt(instruction).add_example(inp,out).build(query)` + example selection by similarity
