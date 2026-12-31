"""Uptime and SLA Calculator. Merge downtime windows, compute uptime percent and remaining error budget."""
def merge_windows(windows):
    ordered=sorted((start,end) for start,end in windows if end>start)
    merged=[]
    for start,end in ordered:
        if merged and start<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(merged[-1][1],end))
        else: merged.append((start,end))
    return merged
def uptime_report(period_start,period_end,downtime,target_percent=99.9):
    if period_end<=period_start: raise ValueError("period end must be after start")
    clipped=[(max(start,period_start),min(end,period_end)) for start,end in downtime]
    merged=merge_windows(clipped)
    down=sum(end-start for start,end in merged)
    total=period_end-period_start
    uptime=100*(1-down/total)
    budget=total*(1-target_percent/100)
    return {"uptime_percent":round(uptime,4),"downtime_seconds":down,
            "error_budget_seconds":round(budget,2),
            "budget_remaining_seconds":round(budget-down,2),
            "meets_target":uptime>=target_percent,"incidents":len(merged)}
