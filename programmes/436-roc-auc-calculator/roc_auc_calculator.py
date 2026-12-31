"""ROC curve points and AUC via Mann-Whitney ranks (ties averaged)."""
def roc_auc(y_true,scores):
    pairs=sorted(zip(scores,y_true)); ranks={}; i=0
    rank_of=[0.0]*len(pairs)
    while i<len(pairs):
        j=i
        while j<len(pairs) and pairs[j][0]==pairs[i][0]: j+=1
        avg=(i+1+j)/2
        for k in range(i,j): rank_of[k]=avg
        i=j
    pos=sum(1 for y in y_true if y==1); neg=len(y_true)-pos
    if pos==0 or neg==0: raise ValueError("need both classes")
    rank_sum=sum(r for r,(_,y) in zip(rank_of,pairs) if y==1)
    return (rank_sum-pos*(pos+1)/2)/(pos*neg)
def roc_curve(y_true,scores):
    thresholds=[float("inf")]+sorted(set(scores),reverse=True)
    pos=sum(1 for y in y_true if y==1); neg=len(y_true)-pos; points=[]
    for t in thresholds:
        tp=sum(1 for y,s in zip(y_true,scores) if y==1 and s>=t)
        fp=sum(1 for y,s in zip(y_true,scores) if y==0 and s>=t)
        points.append((fp/neg,tp/pos,t))
    return points
if __name__=="__main__": print(roc_auc([0,0,1,1],[0.1,0.4,0.35,0.8]))
