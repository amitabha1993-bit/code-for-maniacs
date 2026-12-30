from task_scheduler import *

def test_main():
    assert due_tasks([{'name':'a','at':1},{'name':'b','at':9}],5)==['a']
