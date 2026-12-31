import unittest
import typed_url_path_matcher as m


class TestTypedUrlPathMatcher(unittest.TestCase):
    def test_typed(self):
        self.assertEqual(m.match("/users/{id:int}/posts/{slug:slug}","/users/42/posts/hello-world"),{"id":42,"slug":"hello-world"})
        self.assertIsNone(m.match("/users/{id:int}","/users/abc"))
    def test_wildcard(self):
        self.assertEqual(m.match("/files/*","/files/a/b.txt"),{"wildcard":"a/b.txt"})
        with self.assertRaises(ValueError): m.compile_pattern("/{x:uuid}")


if __name__ == '__main__':
    unittest.main()
