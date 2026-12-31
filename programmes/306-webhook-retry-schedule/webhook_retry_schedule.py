"""Webhook Retry Schedule. Delivery retry timetable with capped exponential backoff and seeded jitter."""
import random
def retry_delays(max_attempts=6,base_seconds=60,max_seconds=86400,jitter=0.2,seed=42):
    rng=random.Random(seed); delays=[]
    for attempt in range(max_attempts):
        delay=min(max_seconds,base_seconds*(2**attempt))
        delay*=1+rng.uniform(-jitter,jitter)
        delays.append(round(delay))
    return delays
def attempt_times(start,**kwargs):
    times=[start]; total=start
    for delay in retry_delays(**kwargs):
        total+=delay; times.append(total)
    return times
def should_retry_status(status):
    return status in (408,425,429) or status>=500
