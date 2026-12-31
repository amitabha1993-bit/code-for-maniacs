"""Feature Flag Evaluator. Kill switch, allowlists and deterministic percentage rollout by user hash."""
import hashlib
def _bucket(flag,user_id):
    digest=hashlib.sha256(f"{flag}:{user_id}".encode()).hexdigest()
    return int(digest[:8],16)%100
def is_enabled(flag,user_id,config):
    rule=config.get(flag)
    if rule is None: return False
    if rule.get("kill_switch"): return False
    if user_id in rule.get("deny",[]): return False
    if user_id in rule.get("allow",[]): return True
    if not rule.get("enabled",False): return False
    rollout=rule.get("rollout_percent",100)
    return _bucket(flag,user_id)<rollout
def evaluate_all(user_id,config):
    return {flag:is_enabled(flag,user_id,config) for flag in config}
