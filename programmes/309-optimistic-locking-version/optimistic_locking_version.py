"""Optimistic Locking. Version-checked updates that surface field-level conflicts instead of overwriting."""
class VersionConflict(Exception):
    def __init__(self,current_version,changed_fields):
        super().__init__(f"version conflict at {current_version}")
        self.current_version=current_version; self.changed_fields=changed_fields
class Record:
    def __init__(self,data): self.data=dict(data); self.version=1
    def update(self,expected_version,changes):
        if expected_version!=self.version:
            changed=[k for k,v in changes.items() if self.data.get(k)!=v]
            raise VersionConflict(self.version,changed)
        self.data.update(changes); self.version+=1
        return self.version
    def snapshot(self): return dict(self.data),self.version
def if_match_version(header):
    if not header: return None
    cleaned=header.strip().strip('"').lstrip("v")
    return int(cleaned) if cleaned.isdigit() else None
