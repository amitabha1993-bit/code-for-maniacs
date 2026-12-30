"""Password Strength Checker - original, stdlib only."""
def strength(pw):
 s=sum([len(pw)>=8,any(c.isupper() for c in pw),any(c.isdigit() for c in pw),any(not c.isalnum() for c in pw)])
 return ['weak','weak','medium','strong','very strong'][s]

if __name__=="__main__":
    print("Password Strength Checker ready")
