"""Tests for Document Chunker."""
import unittest
from document_chunker import *  # noqa: F401,F403


class TestChunker(unittest.TestCase):
    def test_size_and_overlap(self):
        text=" ".join(f"word{i}" for i in range(200))
        chunks=chunk_text(text,chunk_size=200,overlap=40)
        self.assertGreater(len(chunks),1)
        self.assertTrue(all(len(c)<=200 for c in chunks))
    def test_sentence_chunks(self):
        text="One. Two. Three. Four. Five."
        self.assertEqual(chunk_by_sentences(text,2,1)[0],"One. Two.")
    def test_documents_metadata(self):
        out=chunk_documents([{"source":"a.txt","text":"hello world"}])
        self.assertEqual(out[0]["id"],"a.txt#0"); self.assertEqual(out[0]["source"],"a.txt")


if __name__=="__main__":
    unittest.main()
