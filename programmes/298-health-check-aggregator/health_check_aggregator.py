"""Health Check Aggregator. Run named checks, classify ok/degraded/down and report durations."""
import time
def run_health_checks(checks,clock=time.monotonic):
    results={}; worst="ok"
    for name,fn in checks.items():
        start=clock()
        try:
            outcome=fn()
            status=outcome if isinstance(outcome,str) else ("ok" if outcome else "down")
            detail=None
        except Exception as exc:
            status="down"; detail=str(exc)
        if status not in ("ok","degraded","down"): status="down"; detail=f"bad status {status}"
        results[name]={"status":status,"duration_ms":round((clock()-start)*1000,3)}
        if detail: results[name]["detail"]=detail
        if status=="down": worst="down"
        elif status=="degraded" and worst=="ok": worst="degraded"
    return {"status":worst,"checks":results,
            "healthy":sum(1 for r in results.values() if r["status"]=="ok"),"total":len(results)}
def http_status_for(health): return 200 if health["status"]!="down" else 503
