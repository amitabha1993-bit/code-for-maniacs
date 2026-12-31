import unittest
import jwt_claims_validator as m


class TestJwtClaimsValidator(unittest.TestCase):
    def test_valid(self):
        claims={"iss":"auth","aud":["api","web"],"exp":2000,"nbf":900,"iat":950,"sub":"u1"}
        self.assertTrue(m.is_valid(claims,now=1000,issuer="auth",audience="api",required=("sub",)))
    def test_errors(self):
        errors=m.validate_claims({"iss":"x","exp":100},now=1000,issuer="auth",audience="api",required=("sub",),skew=0)
        self.assertEqual(len(errors),4)


if __name__ == '__main__':
    unittest.main()
