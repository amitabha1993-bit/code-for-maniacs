from battery_backup import *

def test_main():
    assert backup_hours(100,12,120)==8.0
