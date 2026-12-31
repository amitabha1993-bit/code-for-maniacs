"""In-memory vector store with cosine search and metadata filters."""
import math
class VectorStore:
    def __init__(self): self.items={}
    @staticmethod
    def _norm(v):
        n=math.sqrt(sum(x*x for x in v)) or 1.0
        return [x/n for x in v]
    def add(self,item_id,vector,text="",metadata=None):
        self.items[item_id]={"vector":self._norm(list(vector)),"text":text,
                             "metadata":metadata or {}}
        return self
    def add_many(self,items):
        for it in items: self.add(it["id"],it["vector"],it.get("text",""),it.get("metadata"))
        return self
    def search(self,query_vector,top_n=5,metadata_filter=None):
        q=self._norm(list(query_vector)); results=[]
        for item_id,item in self.items.items():
            if metadata_filter and any(item["metadata"].get(k)!=v for k,v in metadata_filter.items()):
                continue
            score=sum(a*b for a,b in zip(q,item["vector"]))
            results.append({"id":item_id,"score":round(score,6),"text":item["text"],
                            "metadata":item["metadata"]})
        return sorted(results,key=lambda r:-r["score"])[:top_n]
    def delete(self,item_id): return self.items.pop(item_id,None) is not None
    def __len__(self): return len(self.items)
if __name__=="__main__":
    s=VectorStore().add("a",[1,0],"cat").add("b",[0,1],"dog")
    print(s.search([0.9,0.1]))
