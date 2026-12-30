"""JSON Schema Validator - original, stdlib only."""
def validate(data, required):
 return [f'missing:{k}' for k in required if k not in data]

if __name__=="__main__":
    print("JSON Schema Validator ready")
