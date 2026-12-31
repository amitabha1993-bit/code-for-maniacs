"""Join-key validation. Stdlib only."""
from collections import Counter
def validate_join(left,right,key):
    def stats(rows):
        keys=[r.get(key) for r in rows]
        nulls=sum(1 for k in keys if k in (None,""))
        dup=sum(1 for k,c in Counter(k for k in keys if k not in (None,"")).items() if c>1)
        return nulls,dup,{k for k in keys if k not in (None,"")}
    ln,ld,lk=stats(left); rn,rd,rk=stats(right)
    matched=len(lk&rk)
    return {"left_rows":len(left),"right_rows":len(right),"left_null_keys":ln,
            "right_null_keys":rn,"left_duplicate_keys":ld,"right_duplicate_keys":rd,
            "matched_keys":matched,"left_unmatched_keys":len(lk-rk),
            "right_unmatched_keys":len(rk-lk),
            "match_rate":round(matched/len(lk),4) if lk else 0.0}
if __name__=="__main__":
    print(validate_join([{"id":1},{"id":2},{"id":2}],[{"id":1},{"id":3}],"id"))
