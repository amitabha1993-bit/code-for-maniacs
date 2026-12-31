"""Structured JSON Logger. One JSON object per log line with level, timestamp, context and safe fields."""
import json
LEVELS={"DEBUG":10,"INFO":20,"WARNING":30,"ERROR":40,"CRITICAL":50}
RESERVED={"level","message","timestamp","logger"}
def format_log(level,message,timestamp,logger="app",**fields):
    level=level.upper()
    if level not in LEVELS: raise ValueError(f"unknown level {level}")
    record={"timestamp":timestamp,"level":level,"logger":logger,"message":str(message)}
    for key,value in fields.items():
        record[key if key not in RESERVED else "field_"+key]=value
    return json.dumps(record,default=str,sort_keys=True)
class JsonLogger:
    def __init__(self,name="app",min_level="INFO",sink=None):
        self.name=name; self.min_level=LEVELS[min_level.upper()]; self.lines=[]; self.sink=sink
    def log(self,level,message,timestamp,**fields):
        if LEVELS[level.upper()]<self.min_level: return None
        line=format_log(level,message,timestamp,self.name,**fields)
        self.lines.append(line)
        if self.sink: self.sink(line)
        return line
