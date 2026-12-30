"""Task Scheduler - original, stdlib only."""
def due_tasks(tasks,now):
 return [t['name'] for t in tasks if t['at']<=now]

if __name__=="__main__":
    print("Task Scheduler ready")
