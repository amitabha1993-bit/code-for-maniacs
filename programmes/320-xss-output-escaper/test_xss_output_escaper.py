import unittest
import xss_output_escaper as m


class TestXssOutputEscaper(unittest.TestCase):
    def test_html_and_attr(self):
        self.assertEqual(m.escape_html("<b>Ada</b>"),"&lt;b&gt;Ada&lt;/b&gt;")
        self.assertNotIn('"',m.escape_attr('x" onmouseover="evil'))
    def test_js_and_href(self):
        self.assertNotIn("</script>",m.escape_js_string("</script><script>"))
        self.assertEqual(m.safe_href("javascript:alert(1)"),"#")
        self.assertEqual(m.escape_url_component("a b&c"),"a%20b%26c")


if __name__ == '__main__':
    unittest.main()
