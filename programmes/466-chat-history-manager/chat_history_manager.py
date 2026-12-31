"""Conversation history with token-estimate budgeting."""
def estimate_tokens(text): return max(1,(len(text)+3)//4)
class ChatHistory:
    def __init__(self,max_tokens=2000,system=None):
        self.max_tokens=max_tokens; self.messages=[]
        if system: self.messages.append({"role":"system","content":system})
    def add(self,role,content):
        self.messages.append({"role":role,"content":content}); self.trim(); return self
    def token_count(self):
        return sum(estimate_tokens(m["content"])+4 for m in self.messages)
    def trim(self):
        # drop oldest non-system messages, keep at least the last exchange
        while self.token_count()>self.max_tokens and len(self.messages)>2:
            for i,m in enumerate(self.messages):
                if m["role"]!="system":
                    del self.messages[i]; break
            else: break
        return self
    def to_messages(self): return [dict(m) for m in self.messages]
    def last_user_message(self):
        for m in reversed(self.messages):
            if m["role"]=="user": return m["content"]
        return None
    def clear(self,keep_system=True):
        self.messages=[m for m in self.messages if m["role"]=="system"] if keep_system else []
if __name__=="__main__":
    h=ChatHistory(100,system="You are helpful.")
    h.add("user","hello").add("assistant","hi there")
    print(h.to_messages(),h.token_count())
