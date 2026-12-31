"""Confusion matrix and per-class precision/recall/F1/accuracy."""
from collections import Counter
def confusion_matrix(y_true,y_pred,labels=None):
    labels=labels or sorted(set(y_true)|set(y_pred))
    idx={l:i for i,l in enumerate(labels)}
    m=[[0]*len(labels) for _ in labels]
    for t,p in zip(y_true,y_pred): m[idx[t]][idx[p]]+=1
    return labels,m
def classification_report(y_true,y_pred):
    labels,m=confusion_matrix(y_true,y_pred); report={}
    for i,l in enumerate(labels):
        tp=m[i][i]; fp=sum(m[r][i] for r in range(len(labels)))-tp
        fn=sum(m[i])-tp
        prec=tp/(tp+fp) if tp+fp else 0.0; rec=tp/(tp+fn) if tp+fn else 0.0
        f1=2*prec*rec/(prec+rec) if prec+rec else 0.0
        report[l]={"precision":prec,"recall":rec,"f1":f1,"support":sum(m[i])}
    report["accuracy"]=sum(m[i][i] for i in range(len(labels)))/len(y_true)
    return report
if __name__=="__main__": print(classification_report([1,1,0,0],[1,0,0,0]))
