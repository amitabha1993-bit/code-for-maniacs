"""Route Conflict Detector. Find duplicate or shadowing routes before they ship: same shape, same method."""
def _shape(pattern):
    return tuple("{}" if s.startswith("{") else s for s in pattern.split("/") if s)
def find_conflicts(routes):
    conflicts=[]; seen={}
    for method,pattern in routes:
        method=method.upper(); key=(method,_shape(pattern))
        if key in seen:
            kind="duplicate" if seen[key]==pattern else "shadowed"
            conflicts.append({"type":kind,"method":method,"first":seen[key],"second":pattern})
        else: seen[key]=pattern
        params=[s[1:-1].split(":")[0] for s in pattern.split("/") if s.startswith("{")]
        if len(params)!=len(set(params)):
            conflicts.append({"type":"duplicate_param","method":method,"first":pattern,"second":pattern})
    return conflicts
def is_clean(routes): return not find_conflicts(routes)
