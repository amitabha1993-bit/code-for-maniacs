"""Inventory Alerts - original, stdlib only."""
def low_stock(items, threshold=5):
 return [n for n,q in items.items() if q<threshold]

if __name__=="__main__":
    print("Inventory Alerts ready")
