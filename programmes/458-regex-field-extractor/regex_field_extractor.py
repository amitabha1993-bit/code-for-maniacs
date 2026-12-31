"""Declarative typed field extraction from semi-structured text."""
import re
class FieldExtractor:
    def __init__(self): self.fields=[]
    def add(self,name,pattern,cast=str,default=None,required=False):
        self.fields.append((name,re.compile(pattern,re.IGNORECASE),cast,default,required))
        return self
    def extract(self,text):
        out={}; missing=[]
        for name,pattern,cast,default,required in self.fields:
            m=pattern.search(text)
            if m:
                raw=m.group(1) if m.groups() else m.group(0)
                try: out[name]=cast(raw.replace(",","").strip())
                except (ValueError,AttributeError): out[name]=default
            else:
                out[name]=default
                if required: missing.append(name)
        out["_missing_required"]=missing
        return out
    def extract_all(self,name,text):
        for fname,pattern,cast,_,_ in self.fields:
            if fname==name:
                return [cast((m.group(1) if m.groups() else m.group(0)).replace(",",""))
                        for m in pattern.finditer(text)]
        raise KeyError(name)
if __name__=="__main__":
    ex=FieldExtractor().add("total",r"total[:\s]*([\d,]+\.?\d*)",float,required=True)
    print(ex.extract("Invoice total: 1,250.50 thanks"))
