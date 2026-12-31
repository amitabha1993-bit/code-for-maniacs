"""Timeout Budget Planner. Split a total deadline across stages and track remaining time per stage."""
def allocate_budget(total_ms,stages):
    # stages: {name: weight} or {name: {"weight":w,"min_ms":m}}
    if total_ms<=0: raise ValueError("total must be positive")
    weights={}; minimums={}
    for name,rule in stages.items():
        if isinstance(rule,dict): weights[name]=rule.get("weight",1); minimums[name]=rule.get("min_ms",0)
        else: weights[name]=rule; minimums[name]=0
    if sum(minimums.values())>total_ms: raise ValueError("minimums exceed total budget")
    remaining=total_ms-sum(minimums.values()); weight_sum=sum(weights.values())
    budget={name:minimums[name]+remaining*weights[name]/weight_sum for name in stages}
    return {name:round(value,2) for name,value in budget.items()}
class Deadline:
    def __init__(self,start,total_ms): self.start=start; self.total_ms=total_ms
    def remaining_ms(self,now): return max(0,self.total_ms-(now-self.start)*1000)
    def expired(self,now): return self.remaining_ms(now)<=0
    def stage_timeout_ms(self,now,stage_budget_ms):
        return max(0,min(stage_budget_ms,self.remaining_ms(now)))
