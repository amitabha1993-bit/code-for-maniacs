"""Password Policy Enforcer. Policy checks beyond strength: banned words, username, repeats, sequences, history."""
COMMON={"password","12345678","qwerty123","letmein123","admin123"}
def check_password(password,username="",history=(),min_length=12):
    errors=[]
    if len(password)<min_length: errors.append(f"at least {min_length} characters")
    classes=sum([any(c.islower() for c in password),any(c.isupper() for c in password),
                 any(c.isdigit() for c in password),any(not c.isalnum() for c in password)])
    if classes<3: errors.append("use at least 3 of lower/upper/digit/symbol")
    low=password.lower()
    if low in COMMON or any(word in low for word in ("password","qwerty")): errors.append("contains a common word")
    if username and username.lower() in low: errors.append("must not contain username")
    if password in history: errors.append("must not reuse a previous password")
    run=1
    for a,b in zip(password,password[1:]):
        run=run+1 if a==b else 1
        if run>=4: errors.append("too many repeated characters"); break
    for seq in ("abcd","1234","xyz","9876"):
        if seq in low: errors.append("contains a simple sequence"); break
    return errors
def is_acceptable(password,**kwargs): return not check_password(password,**kwargs)
