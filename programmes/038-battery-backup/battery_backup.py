"""Battery Backup Calculator - original, stdlib only."""
def backup_hours(ah,voltage,load_w,efficiency=0.8):
    return round(ah*voltage*efficiency/load_w,2)
