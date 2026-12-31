"""Boolean field normalisation. Stdlib only."""
TRUE={"true","yes","y","1","on","t"}
FALSE={"false","no","n","0","off","f"}
def to_bool(value):
    if isinstance(value,bool): return value
    if isinstance(value,(int,float)) and value in (0,1): return bool(value)
    s=str(value).strip().lower()
    if s in TRUE: return True
    if s in FALSE: return False
    raise ValueError(f"not boolean: {value}")
def normalise_rows(rows,field):
    out=[]; errors=[]
    for i,r in enumerate(rows):
        nr=dict(r)
        try: nr[field]=to_bool(r.get(field))
        except ValueError: errors.append(i)
        out.append(nr)
    return {"records":out,"error_rows":errors}
if __name__=="__main__":
    print(normalise_rows([{"active":"Yes"},{"active":"0"},{"active":"maybe"}],"active"))
