"""Moving-average forecast. Stdlib only."""
def forecast(values,window=3,horizon=1):
    if window<1 or horizon<1: raise ValueError("window/horizon >= 1")
    if len(values)<window: raise ValueError("not enough history for window")
    nums=[float(v) for v in values]
    level=sum(nums[-window:])/window
    fitted=[None]*(window-1)+[sum(nums[i-window+1:i+1])/window for i in range(window-1,len(nums))]
    return {"level":level,"forecast":[level]*horizon,"fitted":fitted}
if __name__=="__main__":
    print(forecast([10,12,14,16],3,2))
