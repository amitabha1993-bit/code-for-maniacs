"""Few-shot prompt assembly with similarity-based example selection."""
import math, re
from collections import Counter
def _sim(a,b):
    ca,cb=Counter(re.findall(r"[a-z0-9]+",a.lower())),Counter(re.findall(r"[a-z0-9]+",b.lower()))
    keys=set(ca)|set(cb)
    dot=sum(ca[k]*cb[k] for k in keys)
    na=math.sqrt(sum(v*v for v in ca.values())); nb=math.sqrt(sum(v*v for v in cb.values()))
    return dot/(na*nb) if na and nb else 0.0
class FewShotPrompt:
    def __init__(self,instruction,input_label="Input",output_label="Output"):
        self.instruction=instruction; self.examples=[]
        self.input_label=input_label; self.output_label=output_label
    def add_example(self,input_text,output_text):
        self.examples.append((input_text,output_text)); return self
    def select_examples(self,query,k=3):
        ranked=sorted(self.examples,key=lambda e:-_sim(query,e[0]))
        return ranked[:k]
    def build(self,query,max_examples=None,select_similar=False):
        examples=(self.select_examples(query,max_examples)
                  if select_similar and max_examples else
                  self.examples[:max_examples] if max_examples else self.examples)
        parts=[self.instruction,""]
        for inp,out in examples:
            parts.append(f"{self.input_label}: {inp}")
            parts.append(f"{self.output_label}: {out}")
            parts.append("")
        parts.append(f"{self.input_label}: {query}")
        parts.append(f"{self.output_label}:")
        return "\n".join(parts)
if __name__=="__main__":
    p=FewShotPrompt("Classify sentiment.").add_example("great film","positive").add_example("awful film","negative")
    print(p.build("lovely movie"))
