"""Distribution board schedule: ways, load per way, spare ways."""
def db_schedule(circuits,total_ways=12):
    used=len(circuits)
    return {"circuits":circuits,"used_ways":used,"spare_ways":total_ways-used,
            "total_kw":round(sum(c["kw"] for c in circuits),2),
            "warning":"no spare way" if used>=total_ways else None}
