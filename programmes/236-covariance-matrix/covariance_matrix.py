"""Covariance matrix. Stdlib only."""
import statistics
def covariance_matrix(columns):
    # columns: dict name -> equal-length values
    if not columns: raise ValueError("columns required")
    lengths={len(v) for v in columns.values()}
    if len(lengths)!=1 or lengths.pop()<2: raise ValueError("equal length >= 2 required")
    data={k:[float(v) for v in vs] for k,vs in columns.items()}
    means={k:statistics.mean(v) for k,v in data.items()}
    out={}
    for a in data:
        out[a]={}
        for b in data:
            out[a][b]=sum((x-means[a])*(y-means[b]) for x,y in zip(data[a],data[b]))/len(data[a])
    return out
if __name__=="__main__":
    print(covariance_matrix({"x":[1,2,3],"y":[2,4,6]}))
