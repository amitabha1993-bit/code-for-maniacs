"""Email Validator - original, stdlib only."""
import re
def valid_email(e):
 return bool(re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$',e))

if __name__=="__main__":
    print("Email Validator ready")
