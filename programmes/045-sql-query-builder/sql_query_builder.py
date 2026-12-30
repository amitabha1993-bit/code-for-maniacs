"""Parameterised SQL builder - never string-format values. Stdlib only."""
class Query:
    def __init__(self,table): self.table=table; self.where=[]; self.params=[]; self.limit_n=None
    def filter(self,col,op,value):
        assert op in ("=","!=",">","<",">=","<=","LIKE")
        self.where.append(f"{col} {op} ?"); self.params.append(value); return self
    def limit(self,n): self.limit_n=int(n); return self
    def build(self):
        sql=f"SELECT * FROM {self.table}"
        if self.where: sql+=" WHERE "+" AND ".join(self.where)
        if self.limit_n: sql+=f" LIMIT {self.limit_n}"
        return sql,tuple(self.params)
