"""Plan follow-up dates/messages. Planning only - sends nothing."""
from datetime import date,timedelta
def plan(name,start,product="our service"):
    steps=[(0,f"Hi {name}, thanks for asking about {product}."),
           (2,f"Hi {name}, any question about {product}?"),
           (5,f"Hi {name}, shall I send the price list?"),
           (10,f"Hi {name}, last reminder from my side.")]
    return [{"date":(start+timedelta(days=d)).isoformat(),"message":m} for d,m in steps]
