"""Electricity Bill Calculator - original, stdlib only."""
def bill(units,slabs=((100,5),(200,7),(10**9,10))):
    total=prev=0
    for limit,rate in slabs:
        use=max(0,min(units,limit)-prev); total+=use*rate; prev=limit
    return total
