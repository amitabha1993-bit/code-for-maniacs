"""Schema drift detection. Stdlib only."""
def _types(spec):
    if isinstance(spec,dict): return set(spec.get("types",[]))
    return {spec}
def drift(old,new):
    added=sorted(set(new)-set(old)); removed=sorted(set(old)-set(new))
    changed={k:{"old":sorted(_types(old[k])),"new":sorted(_types(new[k]))}
             for k in set(old)&set(new) if _types(old[k])!=_types(new[k])}
    return {"added":added,"removed":removed,"type_changed":changed,
            "has_drift":bool(added or removed or changed)}
if __name__=="__main__":
    print(drift({"id":"int","amt":"float"},{"id":"int","city":"str"}))
