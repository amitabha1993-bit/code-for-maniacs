"""Apriori frequent itemsets and association rules."""
from collections import Counter
from itertools import combinations
def frequent_itemsets(transactions,min_support=0.3):
    txns=[set(t) for t in transactions]; n=len(txns)
    min_count=min_support*n
    counts=Counter(item for t in txns for item in t)
    current={frozenset([i]):c for i,c in counts.items() if c>=min_count}
    all_frequent=dict(current); size=2
    while current:
        items=sorted({i for s in current for i in s},key=str)
        candidates=[frozenset(c) for c in combinations(items,size)
                    if all(frozenset(sub) in current for sub in combinations(c,size-1))]
        current={}
        for cand in candidates:
            c=sum(1 for t in txns if cand<=t)
            if c>=min_count: current[cand]=c
        all_frequent.update(current); size+=1
    return {s:round(c/n,4) for s,c in all_frequent.items()}
def association_rules(transactions,min_support=0.3,min_confidence=0.5):
    freq=frequent_itemsets(transactions,min_support); rules=[]
    for itemset,support in freq.items():
        if len(itemset)<2: continue
        for r in range(1,len(itemset)):
            for antecedent in combinations(sorted(itemset,key=str),r):
                ant=frozenset(antecedent); cons=itemset-ant
                confidence=support/freq[ant]
                if confidence>=min_confidence:
                    lift=confidence/freq[cons] if freq.get(cons) else 0
                    rules.append({"antecedent":sorted(ant,key=str),
                                  "consequent":sorted(cons,key=str),
                                  "support":support,"confidence":round(confidence,4),
                                  "lift":round(lift,4)})
    return sorted(rules,key=lambda r:-r["lift"])
if __name__=="__main__":
    tx=[["milk","bread"],["milk","bread","butter"],["bread","butter"],["milk","bread"]]
    print(association_rules(tx,0.4,0.6))
