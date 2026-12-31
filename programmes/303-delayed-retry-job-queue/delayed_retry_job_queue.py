"""Delayed Retry Job Queue. Schedule jobs with exponential backoff; due jobs pop in time order."""
import heapq,itertools
class DelayedQueue:
    def __init__(self,base_delay=10,max_delay=3600,max_attempts=5):
        self.base=base_delay; self.max_delay=max_delay; self.max_attempts=max_attempts
        self._heap=[]; self._seq=itertools.count(); self.dead=[]
    def delay_for(self,attempt): return min(self.max_delay,self.base*(2**attempt))
    def schedule(self,job,now,attempt=0):
        if attempt>=self.max_attempts:
            self.dead.append(job); return None
        run_at=now+(0 if attempt==0 else self.delay_for(attempt-1))
        heapq.heappush(self._heap,(run_at,next(self._seq),job,attempt))
        return run_at
    def pop_due(self,now):
        due=[]
        while self._heap and self._heap[0][0]<=now:
            _,_,job,attempt=heapq.heappop(self._heap); due.append((job,attempt))
        return due
    def next_run_at(self): return self._heap[0][0] if self._heap else None
