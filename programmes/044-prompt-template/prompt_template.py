"""Safe prompt templates for LLM apps, stdlib only."""
import string
def render(template,**values):
    fields=[f for _,f,_,_ in string.Formatter().parse(template) if f]
    missing=[f for f in fields if f not in values]
    if missing: raise KeyError("missing: "+", ".join(missing))
    return template.format(**values)
def chat_prompt(system,user): return [{"role":"system","content":system},{"role":"user","content":user}]
