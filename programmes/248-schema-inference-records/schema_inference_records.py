"""Schema inference from records. Stdlib only."""
def _type(v):
    if isinstance(v,bool): return "bool"
    if isinstance(v,int): return "int"
    if isinstance(v,float): return "float"
    if isinstance(v,str): return "str"
    if isinstance(v,list): return "list"
    if isinstance(v,dict): return "dict"
    return "null"
def infer(records):
    if not records: raise ValueError("records required")
    fields={}
    for r in records:
        for k in r: fields.setdefault(k,[]).append(r[k])
    out={}
    for k,vals in fields.items():
        types={_type(v) for v in vals if v is not None}
        if types=={"int","float"}: types={"float"}
        out[k]={"types":sorted(types),"presence_rate":round(len(vals)/len(records),4),
                "nullable":any(v is None for v in vals) or len(vals)<len(records)}
    return out
if __name__=="__main__":
    print(infer([{"id":1,"amt":9.5},{"id":2}]))
