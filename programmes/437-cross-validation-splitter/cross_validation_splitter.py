"""K-fold and stratified k-fold index generation."""
import random
from collections import defaultdict
def kfold_indices(n,k=5,shuffle=False,seed=42):
    if k<2 or k>n: raise ValueError("k must be between 2 and n")
    idx=list(range(n))
    if shuffle: random.Random(seed).shuffle(idx)
    folds=[idx[i::k] for i in range(k)]
    return [([i for j,f in enumerate(folds) if j!=t for i in f],folds[t]) for t in range(k)]
def stratified_kfold(y,k=5,seed=42):
    rng=random.Random(seed); by_class=defaultdict(list)
    for i,label in enumerate(y): by_class[label].append(i)
    folds=[[] for _ in range(k)]
    for label in sorted(by_class,key=str):
        members=by_class[label][:]; rng.shuffle(members)
        for t,i in enumerate(members): folds[t%k].append(i)
    return [([i for j,f in enumerate(folds) if j!=t for i in f],sorted(folds[t])) for t in range(k)]
if __name__=="__main__": print([len(t) for _,t in kfold_indices(10,5)])
