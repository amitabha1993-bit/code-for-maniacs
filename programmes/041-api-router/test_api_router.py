from api_router import Router
def test_main():
    r=Router(); r.add("GET","/users/{id}",lambda id:{"id":id})
    assert r.handle("GET","/users/7")== (200,{"id":"7"})
    assert r.handle("GET","/nope")[0]==404
