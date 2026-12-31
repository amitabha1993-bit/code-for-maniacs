"""Structured prompt builder: sections, variables with defaults, conditionals."""
import re
class PromptBuilder:
    def __init__(self):
        self.sections=[]; self.variables={}
    def section(self,name,text,when=True):
        if when: self.sections.append((name,text))
        return self
    def variable(self,name,value=None,default=None,required=False):
        self.variables[name]={"value":value,"default":default,"required":required}
        return self
    def set(self,name,value):
        if name not in self.variables: self.variable(name)
        self.variables[name]["value"]=value; return self
    def missing(self):
        return [n for n,v in self.variables.items()
                if v["required"] and v["value"] is None and v["default"] is None]
    def build(self):
        missing=self.missing()
        if missing: raise ValueError(f"missing required variables: {missing}")
        values={n:(v["value"] if v["value"] is not None else v["default"])
                for n,v in self.variables.items()}
        parts=[]
        for name,text in self.sections:
            rendered=re.sub(r"\{(\w+)\}",
                            lambda m:str(values.get(m.group(1),m.group(0))),text)
            parts.append(f"## {name}\n{rendered}" if name else rendered)
        return "\n\n".join(parts)
if __name__=="__main__":
    p=(PromptBuilder().section("Role","You are a {role}.")
       .section("Task","Explain {topic} simply.")
       .variable("role",default="teacher").variable("topic","gravity",required=True))
    print(p.build())
