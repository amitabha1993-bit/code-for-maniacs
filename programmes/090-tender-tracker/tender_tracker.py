from datetime import date
def days_left(deadline, today=None):
    return (deadline-(today or date.today())).days
def status(deadline, today=None):
    d=days_left(deadline,today)
    return "OVERDUE" if d<0 else "URGENT" if d<=3 else "OK"
if __name__=="__main__":
    from datetime import timedelta
    print(status(date.today()+timedelta(days=2)))
