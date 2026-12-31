"""User-based collaborative filtering with mean-centred cosine similarity."""
import math
class UserCF:
    def __init__(self,ratings):
        # ratings: {user: {item: rating}}
        self.ratings={u:dict(r) for u,r in ratings.items()}
        self.means={u:sum(r.values())/len(r) for u,r in ratings.items() if r}
    def similarity(self,u,v):
        common=set(self.ratings.get(u,{}))&set(self.ratings.get(v,{}))
        if not common: return 0.0
        num=sum((self.ratings[u][i]-self.means[u])*(self.ratings[v][i]-self.means[v]) for i in common)
        du=math.sqrt(sum((self.ratings[u][i]-self.means[u])**2 for i in common))
        dv=math.sqrt(sum((self.ratings[v][i]-self.means[v])**2 for i in common))
        return num/(du*dv) if du and dv else 0.0
    def predict(self,user,item):
        num=den=0.0
        for other in self.ratings:
            if other==user or item not in self.ratings[other]: continue
            sim=self.similarity(user,other)
            if sim<=0: continue
            num+=sim*(self.ratings[other][item]-self.means[other]); den+=abs(sim)
        if den==0: return self.means.get(user,0.0)
        return self.means[user]+num/den
    def recommend(self,user,n=5):
        seen=set(self.ratings.get(user,{}))
        items={i for r in self.ratings.values() for i in r}-seen
        scored=sorted(((i,self.predict(user,i)) for i in items),key=lambda p:-p[1])
        return scored[:n]
if __name__=="__main__":
    ratings={"a":{"m1":5,"m2":3,"m3":4},"b":{"m1":5,"m2":3,"m4":5},"c":{"m1":1,"m4":1}}
    print(UserCF(ratings).recommend("a"))
