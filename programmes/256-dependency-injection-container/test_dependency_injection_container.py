import unittest
import dependency_injection_container as m


class TestDependencyInjectionContainer(unittest.TestCase):
    def test_singleton_and_transient(self):
        c=m.Container(); c.register("db",lambda c:object(),singleton=True); c.register("req",lambda c:object())
        self.assertIs(c.resolve("db"),c.resolve("db")); self.assertIsNot(c.resolve("req"),c.resolve("req"))
    def test_dependency_and_override(self):
        c=m.Container(); c.register("cfg",lambda c:{"env":"prod"},singleton=True)
        c.register("svc",lambda c:"svc-"+c.resolve("cfg")["env"])
        self.assertEqual(c.resolve("svc"),"svc-prod"); c.override("cfg",{"env":"test"})
        self.assertEqual(c.resolve("svc"),"svc-test")
        with self.assertRaises(KeyError): c.resolve("missing")


if __name__ == '__main__':
    unittest.main()
