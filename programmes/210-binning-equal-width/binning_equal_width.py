"""Equal-width binning. Stdlib only."""
def equal_width_bins(values,n_bins=5):
    if not values: raise ValueError("values required")
    if n_bins<1: raise ValueError("n_bins >= 1")
    lo,hi=float(min(values)),float(max(values))
    if lo==hi: return {"edges":[lo,hi],"assignments":[0]*len(values),"counts":[len(values)]}
    width=(hi-lo)/n_bins; edges=[lo+i*width for i in range(n_bins+1)]
    assign=[min(int((float(v)-lo)/width),n_bins-1) for v in values]
    counts=[assign.count(i) for i in range(n_bins)]
    return {"edges":edges,"assignments":assign,"counts":counts}
if __name__=="__main__":
    print(equal_width_bins([0,10,20,30,40],4))
