"""Weather Unit Converter - original, stdlib only."""
def c_to_f(c): return round(c*9/5+32,2)
def f_to_c(f): return round((f-32)*5/9,2)

if __name__=="__main__":
    print("Weather Unit Converter ready")
