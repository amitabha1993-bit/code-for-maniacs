"""Frequency distribution. Stdlib only."""
from collections import Counter
def frequency(values):
    if not values: raise ValueError("values required")
    counts=Counter(values); total=len(values); cum=0; out=[]
    for value,count in counts.most_common():
        cum+=count
        out.append({"value":value,"count":count,"share":round(count/total,4),
                    "cumulative_share":round(cum/total,4)})
    return out
if __name__=="__main__":
    print(frequency(["a","b","a","c","a"]))
