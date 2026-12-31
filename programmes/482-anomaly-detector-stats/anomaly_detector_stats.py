"""Statistical anomaly detection: z-score, IQR fences, rolling window."""
import statistics
def zscore_anomalies(series,threshold=3.0):
    if len(series)<2: return []
    mu=statistics.mean(series); sd=statistics.pstdev(series)
    if sd==0: return []
    return [{"index":i,"value":v,"zscore":round((v-mu)/sd,3)}
            for i,v in enumerate(series) if abs((v-mu)/sd)>threshold]
def iqr_anomalies(series,k=1.5):
    if len(series)<4: return []
    q1,_,q3=statistics.quantiles(series,n=4,method="inclusive")
    iqr=q3-q1; lo,hi=q1-k*iqr,q3+k*iqr
    return [{"index":i,"value":v,"lower":lo,"upper":hi}
            for i,v in enumerate(series) if v<lo or v>hi]
def rolling_anomalies(series,window=10,threshold=3.0):
    out=[]
    for i in range(window,len(series)):
        hist=series[i-window:i]
        mu=statistics.mean(hist); sd=statistics.pstdev(hist)
        if sd and abs(series[i]-mu)/sd>threshold:
            out.append({"index":i,"value":series[i],
                        "expected":round(mu,3),"zscore":round((series[i]-mu)/sd,3)})
    return out
if __name__=="__main__":
    print(zscore_anomalies([10]*20+[100],2.5),iqr_anomalies([1,2,3,4,5,100]))
