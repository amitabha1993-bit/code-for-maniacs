"""Train/test split with optional stratification."""
import random
from collections import defaultdict
def train_test_split(X,y,test_ratio=0.25,seed=42,stratify=True):
    rng=random.Random(seed); test_idx=set()
    if stratify:
        groups=defaultdict(list)
        for i,label in enumerate(y): groups[label].append(i)
        for members in groups.values():
            members=members[:]; rng.shuffle(members)
            take=max(1,round(len(members)*test_ratio)) if len(members)>1 else 0
            test_idx.update(members[:take])
    else:
        idx=list(range(len(X))); rng.shuffle(idx)
        test_idx=set(idx[:round(len(X)*test_ratio)])
    Xtr=[X[i] for i in range(len(X)) if i not in test_idx]
    ytr=[y[i] for i in range(len(y)) if i not in test_idx]
    Xte=[X[i] for i in sorted(test_idx)]; yte=[y[i] for i in sorted(test_idx)]
    return Xtr,Xte,ytr,yte
if __name__=="__main__":
    print(train_test_split(list(range(20)),[0]*10+[1]*10))
