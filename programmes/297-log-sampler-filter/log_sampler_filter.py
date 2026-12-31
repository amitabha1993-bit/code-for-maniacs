"""Log Sampler and Filter. Level filtering plus deterministic sampling so noisy logs stay affordable."""
import hashlib
LEVELS={"DEBUG":10,"INFO":20,"WARNING":30,"ERROR":40,"CRITICAL":50}
class LogSampler:
    def __init__(self,min_level="INFO",sample_rate=1.0,always_keep=("ERROR","CRITICAL")):
        if not 0<=sample_rate<=1: raise ValueError("sample_rate must be 0..1")
        self.min_level=LEVELS[min_level.upper()]; self.rate=sample_rate
        self.always={x.upper() for x in always_keep}
    def should_log(self,level,key):
        level=level.upper()
        if LEVELS[level]<self.min_level: return False
        if level in self.always or self.rate>=1: return True
        bucket=int(hashlib.sha256(str(key).encode()).hexdigest()[:8],16)%10000
        return bucket<self.rate*10000
    def filter(self,records):
        return [r for r in records if self.should_log(r["level"],r.get("key",r.get("message","")))]
