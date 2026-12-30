"""CSV to JSON Converter - original, stdlib only."""
import csv,io,json
def csv_to_json(text):
 return json.dumps(list(csv.DictReader(io.StringIO(text))))

if __name__=="__main__":
    print("CSV to JSON Converter ready")
