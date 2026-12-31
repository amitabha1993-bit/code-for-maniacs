"""Anti join. Stdlib only."""
def anti_join(left,right,key):
    if not key: raise ValueError("key required")
    right_keys={r.get(key) for r in right}
    return [l for l in left if l.get(key) not in right_keys]
if __name__=="__main__":
    print(anti_join([{"id":1},{"id":2}],[{"id":1}],"id"))
