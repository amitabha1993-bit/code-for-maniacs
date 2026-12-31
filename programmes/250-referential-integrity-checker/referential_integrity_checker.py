"""Referential integrity check. Stdlib only."""
def check(parents,children,parent_key,child_key):
    parent_keys={r.get(parent_key) for r in parents}
    orphans=[r for r in children if r.get(child_key) not in (None,"")
             and r.get(child_key) not in parent_keys]
    null_fk=sum(1 for r in children if r.get(child_key) in (None,""))
    return {"parent_keys":len(parent_keys),"children":len(children),
            "orphans":orphans,"orphan_count":len(orphans),"null_fk":null_fk,
            "ok":not orphans}
if __name__=="__main__":
    print(check([{"id":1},{"id":2}],[{"cid":1},{"cid":9}],"id","cid"))
