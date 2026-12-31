"""ETL pipeline runner. Stdlib only."""
def run_pipeline(data,stages):
    # stages: list of (name, callable)
    if not stages: raise ValueError("stages required")
    log=[]; current=data
    for name,fn in stages:
        if not callable(fn): raise ValueError(f"stage {name} not callable")
        before=len(current) if hasattr(current,"__len__") else None
        try: current=fn(current)
        except Exception as exc:
            return {"ok":False,"failed_stage":name,"error":str(exc),"log":log,"data":None}
        after=len(current) if hasattr(current,"__len__") else None
        log.append({"stage":name,"rows_in":before,"rows_out":after})
    return {"ok":True,"failed_stage":None,"error":None,"log":log,"data":current}
if __name__=="__main__":
    stages=[("clean",lambda rs:[r for r in rs if r["qty"]>0]),
            ("double",lambda rs:[{**r,"qty":r["qty"]*2} for r in rs])]
    print(run_pipeline([{"qty":2},{"qty":0}],stages))
