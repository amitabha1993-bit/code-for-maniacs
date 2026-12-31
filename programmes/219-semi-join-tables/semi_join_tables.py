"""Semi join. Stdlib only."""
def semi_join(left,right,key):
    if not key: raise ValueError("key required")
    right_keys={r.get(key) for r in right}
    return [l for l in left if l.get(key) in right_keys]
if __name__=="__main__":
    print(semi_join([{"id":1},{"id":2}],[{"id":1},{"id":1}],"id"))
