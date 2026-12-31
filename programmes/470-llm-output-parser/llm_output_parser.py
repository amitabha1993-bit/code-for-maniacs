"""Parse structured data out of messy LLM responses."""
import json, re
def extract_json(text):
    fenced=re.search(r"```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```",text,re.DOTALL)
    candidates=[]
    if fenced: candidates.append(fenced.group(1))
    for m in re.finditer(r"(\{.*\}|\[.*\])",text,re.DOTALL):
        candidates.append(m.group(1))
    for cand in candidates:
        # try progressively shorter suffixes to handle trailing prose
        for end in range(len(cand),0,-1):
            try: return json.loads(cand[:end])
            except json.JSONDecodeError: continue
    raise ValueError("no JSON found")
def extract_code_blocks(text):
    return [{"language":m.group(1) or "text","code":m.group(2).strip()}
            for m in re.finditer(r"```(\w*)\n(.*?)```",text,re.DOTALL)]
def parse_key_values(text):
    out={}
    for line in text.splitlines():
        m=re.match(r"\s*[-*]?\s*([^:=\n]{1,60})[:=]\s*(.+)",line)
        if m: out[m.group(1).strip().lower()]=m.group(2).strip()
    return out
def parse_numbered_steps(text):
    steps=[]
    for m in re.finditer(r"^\s*\d+[.)]\s*(.+)$",text,re.MULTILINE):
        steps.append(m.group(1).strip())
    return steps
def extract_final_answer(text):
    m=re.search(r"(?:final answer|answer)\s*[:\-]\s*(.+)",text,re.IGNORECASE)
    return m.group(1).strip() if m else None
if __name__=="__main__":
    print(extract_json('Sure! ```json {"a": 1} ``` hope that helps'))
