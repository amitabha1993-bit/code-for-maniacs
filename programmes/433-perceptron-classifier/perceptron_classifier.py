"""Classic perceptron with mistake-driven updates."""
class Perceptron:
    def __init__(self,epochs=100,lr=1.0): self.epochs=epochs; self.lr=lr
    def fit(self,X,y):
        labels=[1 if v==1 else -1 for v in y]; d=len(X[0])
        w=[0.0]*d; b=0.0; self.mistakes_=[]
        for _ in range(self.epochs):
            mistakes=0
            for r,yi in zip(X,labels):
                if yi*(sum(wj*xj for wj,xj in zip(w,r))+b)<=0:
                    for j in range(d): w[j]+=self.lr*yi*r[j]
                    b+=self.lr*yi; mistakes+=1
            self.mistakes_.append(mistakes)
            if mistakes==0: break
        self.w_,self.b_=w,b; return self
    def predict(self,X):
        return [1 if sum(wj*xj for wj,xj in zip(self.w_,r))+self.b_>0 else -1 for r in X]
if __name__=="__main__":
    print(Perceptron().fit([[0,0],[0,1],[5,5],[6,5]],[-1,-1,1,1]).predict([[0,0],[9,9]]))
