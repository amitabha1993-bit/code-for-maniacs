from jwt_hs256 import create,verify
def test_main():
    t=create("s",{"user":"amitabha"}); assert verify("s",t)["user"]=="amitabha"
    try: verify("wrong",t); assert False
    except ValueError: pass
