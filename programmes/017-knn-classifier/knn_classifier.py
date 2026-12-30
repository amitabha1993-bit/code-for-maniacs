"""KNN Classifier - original, stdlib only."""
def knn(points,labels,q,k=1):
 d=sorted(zip(points,labels),key=lambda p:sum((a-b)**2 for a,b in zip(p[0],q)));return d[0][1]

if __name__=="__main__":
    print("KNN Classifier ready")
