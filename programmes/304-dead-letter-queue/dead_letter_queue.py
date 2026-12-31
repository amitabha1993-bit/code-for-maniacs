"""Dead Letter Queue. Park failed jobs with reasons, replay eligible ones, purge old entries."""
class DeadLetterQueue:
    def __init__(self): self._items=[]
    def add(self,job,reason,attempts,now):
        entry={"job":job,"reason":str(reason),"attempts":attempts,"failed_at":now,"replays":0}
        self._items.append(entry); return entry
    def stats(self):
        by_reason={}
        for item in self._items: by_reason[item["reason"]]=by_reason.get(item["reason"],0)+1
        return {"total":len(self._items),"by_reason":by_reason}
    def replayable(self,max_attempts=5):
        return [item for item in self._items if item["attempts"]<max_attempts]
    def replay(self,job_id,key="id"):
        for index,item in enumerate(self._items):
            if isinstance(item["job"],dict) and item["job"].get(key)==job_id:
                return self._items.pop(index)["job"]
        return None
    def purge_older_than(self,now,max_age):
        before=len(self._items)
        self._items=[i for i in self._items if now-i["failed_at"]<=max_age]
        return before-len(self._items)
