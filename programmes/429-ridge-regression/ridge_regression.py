"""Ridge regression: (X^T X + alpha I)^-1 X^T y with unpenalised intercept."""
def _solve(A,b):
    n=len(b); M=[row[:]+[b[i]] for i,row in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
        piv=M[c][c]
        for r in range(n):
            if r!=c:
                f=M[r][c]/piv
                for k in range(c,n+1): M[r][k]-=f*M[c][k]
    return [M[i][n]/M[i][i] for i in range(n)]
class RidgeRegression:
    def __init__(self,alpha=1.0): self.alpha=alpha
    def fit(self,X,y):
        Z=[[1.0]+list(r) for r in X]; d=len(Z[0])
        A=[[sum(Z[i][a]*Z[i][b] for i in range(len(Z))) for b in range(d)] for a in range(d)]
        for j in range(1,d): A[j][j]+=self.alpha
        b=[sum(Z[i][a]*y[i] for i in range(len(Z))) for a in range(d)]
        w=_solve(A,b); self.intercept_,self.coef_=w[0],w[1:]; return self
    def predict(self,X):
        return [self.intercept_+sum(c*v for c,v in zip(self.coef_,r)) for r in X]
if __name__=="__main__":
    print(RidgeRegression(0.01).fit([[0],[1],[2],[3]],[1,3,5,7]).predict([[4]]))
