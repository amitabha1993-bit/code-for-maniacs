"""Path Traversal Guard. Join user paths under a base directory, rejecting escapes and null bytes."""
import os
def safe_join(base,user_path,allowed_extensions=None):
    if not user_path or "\x00" in user_path: raise ValueError("invalid path")
    base_abs=os.path.abspath(base)
    candidate=os.path.abspath(os.path.join(base_abs,user_path))
    if candidate!=base_abs and not candidate.startswith(base_abs+os.sep):
        raise ValueError("path escapes base directory")
    if allowed_extensions:
        ext=os.path.splitext(candidate)[1].lower()
        if ext not in allowed_extensions: raise ValueError(f"extension {ext} not allowed")
    return candidate
def is_safe(base,user_path,**kwargs):
    try: safe_join(base,user_path,**kwargs); return True
    except ValueError: return False
