import unittest
import mini_fastapi_router as m


class TestMiniFastapiRouter(unittest.TestCase):
    def test_param_route(self):
        r=m.Router(); r.add("GET","/users/{id}",lambda id:{"id":id})
        self.assertEqual(r.dispatch("GET","/users/7"),(200,{"id":"7"}))
    def test_404_and_405(self):
        r=m.Router(); r.add("GET","/health",lambda:{"ok":True})
        self.assertEqual(r.dispatch("GET","/no")[0],404)
        status,body=r.dispatch("POST","/health"); self.assertEqual(status,405); self.assertEqual(body["allow"],["GET"])


if __name__ == '__main__':
    unittest.main()
