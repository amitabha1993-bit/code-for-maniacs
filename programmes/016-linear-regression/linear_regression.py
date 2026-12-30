"""Linear Regression - original, stdlib only."""
def fit(xs,ys):
 n=len(xs);mx=sum(xs)/n;my=sum(ys)/n;m=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs);return m,my-m*mx

if __name__=="__main__":
    print("Linear Regression ready")
