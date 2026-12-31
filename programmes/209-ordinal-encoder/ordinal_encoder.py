"""Ordinal encoding. Stdlib only."""
def ordinal_encode(values,order,unknown=-1):
    if not order or len(set(order))!=len(order): raise ValueError("order must be unique, non-empty")
    m={str(v):i for i,v in enumerate(order)}
    return [m.get(str(v),unknown) for v in values]
def ordinal_decode(codes,order):
    return [order[c] if isinstance(c,int) and 0<=c<len(order) else None for c in codes]
if __name__=="__main__":
    print(ordinal_encode(["low","high","medium"],["low","medium","high"]))
