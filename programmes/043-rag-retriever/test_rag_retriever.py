from rag_retriever import chunk,search
def test_main():
    assert chunk("a b c d",2,0)==["a b","c d"]
    top=search(["cable size voltage drop","cooking rice recipe"],"voltage cable")
    assert "cable" in top[0][1]
