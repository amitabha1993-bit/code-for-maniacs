from webhook_verifier import sign,verify
def test_main():
    s=sign("key","hello"); assert verify("key","hello",s)
    assert not verify("key","tampered",s)
