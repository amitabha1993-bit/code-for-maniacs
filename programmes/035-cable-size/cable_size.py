"""Cable Size Helper - original, stdlib only."""
def cable_size(current_a):
    for size,cap in [(1.5,16),(2.5,25),(4,32),(6,40),(10,63),(16,85)]:
        if current_a<=cap: return size
    return None
