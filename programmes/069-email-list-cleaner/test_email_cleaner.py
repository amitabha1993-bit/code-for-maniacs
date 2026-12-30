from email_cleaner import clean
def test_main():
    r=clean(["A@x.com","a@x.com","bad","info@y.com"])
    assert r["good"]==["a@x.com"] and r["role"]==["info@y.com"] and r["bad"]==["bad"]
