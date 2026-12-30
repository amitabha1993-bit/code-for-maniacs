"""OTP Generator - original, stdlib only."""
import secrets
def make_otp(n=6):
 return ''.join(secrets.choice('0123456789') for _ in range(n))

if __name__=="__main__":
    print("OTP Generator ready")
