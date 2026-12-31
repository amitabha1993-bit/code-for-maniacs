import unittest
import webhook_signer_timestamp as m


class TestWebhookSignerTimestamp(unittest.TestCase):
    def test_sign_verify(self):
        header=m.sign_webhook("demo-secret",'{"id":1}',now=1000)
        self.assertTrue(m.verify_webhook("demo-secret",'{"id":1}',header,now=1100))
    def test_tamper_and_replay(self):
        header=m.sign_webhook("demo-secret",'{"id":1}',now=1000)
        with self.assertRaises(ValueError): m.verify_webhook("demo-secret",'{"id":2}',header,now=1100)
        with self.assertRaises(ValueError): m.verify_webhook("demo-secret",'{"id":1}',header,now=1000+10000)


if __name__ == '__main__':
    unittest.main()
