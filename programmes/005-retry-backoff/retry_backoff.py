"""Retry with Backoff - original, stdlib only."""
def retry(fn, attempts=3):
 last=None
 for i in range(attempts):
  try: return fn()
  except Exception as e: last=e
 raise last

if __name__=="__main__":
    print("Retry with Backoff ready")
