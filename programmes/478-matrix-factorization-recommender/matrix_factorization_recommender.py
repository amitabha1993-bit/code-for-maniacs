"""Matrix factorization with user/item biases trained by SGD."""
import random
class MatrixFactorization:
    def __init__(self,n_factors=8,lr=0.02,reg=0.02,epochs=60,seed=42):
        self.k=n_factors; self.lr=lr; self.reg=reg; self.epochs=epochs; self.seed=seed
    def fit(self,triples):
        rng=random.Random(self.seed)
        self.mu_=sum(r for _,_,r in triples)/len(triples)
        self.user_bias={}; self.item_bias={}; self.P={}; self.Q={}
        for u,i,_ in triples:
            self.P.setdefault(u,[rng.uniform(-0.1,0.1) for _ in range(self.k)])
            self.Q.setdefault(i,[rng.uniform(-0.1,0.1) for _ in range(self.k)])
            self.user_bias.setdefault(u,0.0); self.item_bias.setdefault(i,0.0)
        data=list(triples)
        for _ in range(self.epochs):
            rng.shuffle(data)
            for u,i,r in data:
                pred=self.predict(u,i); err=r-pred
                self.user_bias[u]+=self.lr*(err-self.reg*self.user_bias[u])
                self.item_bias[i]+=self.lr*(err-self.reg*self.item_bias[i])
                pu,qi=self.P[u][:],self.Q[i][:]
                for f in range(self.k):
                    self.P[u][f]+=self.lr*(err*qi[f]-self.reg*pu[f])
                    self.Q[i][f]+=self.lr*(err*pu[f]-self.reg*qi[f])
        return self
    def predict(self,user,item):
        base=self.mu_+self.user_bias.get(user,0)+self.item_bias.get(item,0)
        if user in self.P and item in self.Q:
            base+=sum(a*b for a,b in zip(self.P[user],self.Q[item]))
        return base
    def recommend(self,user,items,n=5,seen=None):
        seen=seen or set()
        scored=sorted(((i,self.predict(user,i)) for i in items if i not in seen),
                      key=lambda p:-p[1])
        return scored[:n]
if __name__=="__main__":
    triples=[("a","x",5),("a","y",1),("b","x",5),("b","y",1),("b","z",5)]
    m=MatrixFactorization().fit(triples); print(m.predict("a","z"))
