"""Readiness and Liveness Probes. Kubernetes-style probes: startup grace, heartbeat age, required dependencies."""
def liveness(last_heartbeat,now,max_age=30,started_at=0,startup_grace=60):
    if now-started_at<startup_grace: return {"alive":True,"reason":"startup grace"}
    age=now-last_heartbeat
    return {"alive":age<=max_age,"reason":f"heartbeat age {age}s","age":age}
def readiness(dependencies,required):
    missing=[name for name in required if not dependencies.get(name)]
    optional_down=[name for name,ok in dependencies.items() if not ok and name not in required]
    return {"ready":not missing,"missing_required":missing,"optional_down":optional_down,
            "status":"ready" if not missing else "not_ready"}
def probe_summary(last_heartbeat,now,dependencies,required,**kwargs):
    live=liveness(last_heartbeat,now,**kwargs); ready=readiness(dependencies,required)
    return {"live":live,"ready":ready,"serve_traffic":live["alive"] and ready["ready"]}
