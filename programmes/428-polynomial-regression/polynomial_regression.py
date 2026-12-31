"""Polynomial regression solved with Gaussian elimination on normal equations."""
def _solve(A,b):
    n=len(b); M=[row[:]+[b[i]] for i,row in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
        piv=M[c][c]
        if abs(piv)<1e-12: raise ValueError("singular system")
        for r in range(n):
            if r!=c:
                f=M[r][c]/piv
                for k in range(c,n+1): M[r][k]-=f*M[c][k]
    return [M[i][n]/M[i][i] for i in range(n)]
class PolynomialRegression:
    def __init__(self,degree=2): self.degree=degree
    def fit(self,x,y):
        d=self.degree+1
        A=[[sum(v**(i+j) for v in x) for j in range(d)] for i in range(d)]
        b=[sum(yi*(xi**i) for xi,yi in zip(x,y)) for i in range(d)]
        self.coef_=_solve(A,b); return self
    def predict(self,xs):
        return [sum(c*(v**i) for i,c in enumerate(self.coef_)) for v in xs]
if __name__=="__main__":
    m=PolynomialRegression(2).fit([0,1,2,3],[1,3,7,13]); print(m.coef_, m.predict([4]))
