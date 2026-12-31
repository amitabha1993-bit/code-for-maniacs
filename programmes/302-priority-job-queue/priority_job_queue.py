"""Priority Job Queue with Aging. Heap job queue where waiting jobs age upward so low priority still runs."""
import heapq,itertools
class PriorityJobQueue:
    def __init__(self,aging_per_second=0.01):
        self._heap=[]; self._seq=itertools.count(); self.aging=aging_per_second
    def push(self,job,priority,now):
        # lower priority number = sooner; store enqueue time for aging
        heapq.heappush(self._heap,(priority,next(self._seq),now,job))
    def _effective(self,entry,now):
        priority,seq,enqueued,job=entry
        return priority-max(0,now-enqueued)*self.aging
    def pop(self,now):
        if not self._heap: return None
        # re-rank by aged priority (small queues; clarity over asymptotics)
        self._heap.sort(key=lambda e:(self._effective(e,now),e[1]))
        return self._heap.pop(0)[3]
    def __len__(self): return len(self._heap)
    def peek(self,now):
        if not self._heap: return None
        return min(self._heap,key=lambda e:(self._effective(e,now),e[1]))[3]
