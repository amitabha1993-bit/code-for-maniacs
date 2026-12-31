"""Agglomerative clustering with single/complete/average linkage."""
import math
def _d(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def _linkage(X,A,B,mode):
    ds=[_d(X[i],X[j]) for i in A for j in B]
    return min(ds) if mode=="single" else max(ds) if mode=="complete" else sum(ds)/len(ds)
def merge_history(X, linkage="average"):
    clusters=[[i] for i in range(len(X))]; history=[]
    while len(clusters)>1:
        best=None
        for a in range(len(clusters)):
            for b in range(a+1,len(clusters)):
                d=_linkage(X,clusters[a],clusters[b],linkage)
                if best is None or d<best[0]: best=(d,a,b)
        d,a,b=best; history.append((sorted(clusters[a]),sorted(clusters[b]),round(d,6)))
        clusters[a]=clusters[a]+clusters[b]; del clusters[b]
    return history
def agglomerative(X,k=2,linkage="average"):
    clusters=[[i] for i in range(len(X))]
    while len(clusters)>k:
        best=None
        for a in range(len(clusters)):
            for b in range(a+1,len(clusters)):
                d=_linkage(X,clusters[a],clusters[b],linkage)
                if best is None or d<best[0]: best=(d,a,b)
        _,a,b=best; clusters[a]+=clusters[b]; del clusters[b]
    labels=[0]*len(X)
    for c,members in enumerate(clusters):
        for i in members: labels[i]=c
    return labels
if __name__=="__main__": print(agglomerative([[0],[1],[50],[51]],2))
