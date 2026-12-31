"""Moving-average smoothing and forecasting."""
def simple_moving_average(series,window=3):
    if window<1: raise ValueError("window >= 1")
    return [sum(series[i-window+1:i+1])/window
            for i in range(window-1,len(series))]
def weighted_moving_average(series,weights):
    wsum=sum(weights); k=len(weights)
    return [sum(series[i-k+1+j]*weights[j] for j in range(k))/wsum
            for i in range(k-1,len(series))]
def exponential_moving_average(series,alpha=0.3):
    if not series: return []
    out=[float(series[0])]
    for v in series[1:]:
        out.append(alpha*v+(1-alpha)*out[-1])
    return out
def forecast_sma(series,window=3,steps=3):
    history=list(series); forecasts=[]
    for _ in range(steps):
        nxt=sum(history[-window:])/window
        forecasts.append(nxt); history.append(nxt)
    return forecasts
if __name__=="__main__": print(simple_moving_average([1,2,3,4,5],3),forecast_sma([10,12,14],2,3))
