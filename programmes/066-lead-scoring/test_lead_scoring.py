from lead_scoring import score,rank
def test_main():
    hot={"name":"A","budget":5000,"replied":True,"phone":"9"}
    cold={"name":"B"}
    assert score(hot)>score(cold) and rank([cold,hot])[0]["name"]=="A"
