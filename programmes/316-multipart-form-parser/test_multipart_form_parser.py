import unittest
import multipart_form_parser as m


class TestMultipartFormParser(unittest.TestCase):
    def test_fields_and_file(self):
        body=(b"--BOUND\r\nContent-Disposition: form-data; name=\"title\"\r\n\r\nHello\r\n"
              b"--BOUND\r\nContent-Disposition: form-data; name=\"doc\"; filename=\"a.txt\"\r\n"
              b"Content-Type: text/plain\r\n\r\nfile-body\r\n--BOUND--\r\n")
        fields,files=m.parse_multipart(body,"multipart/form-data; boundary=BOUND")
        self.assertEqual(fields,{"title":"Hello"})
        self.assertEqual(files["doc"]["filename"],"a.txt"); self.assertEqual(files["doc"]["data"],b"file-body")
    def test_missing_boundary(self):
        with self.assertRaises(ValueError): m.parse_multipart(b"x","text/plain")


if __name__ == '__main__':
    unittest.main()
