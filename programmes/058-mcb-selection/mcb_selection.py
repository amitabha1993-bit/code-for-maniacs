"""Pick standard MCB rating and curve for a load current."""
def select_mcb(load_a,load_type="lighting"):
    sizes=[6,10,16,20,25,32,40,50,63]
    rating=next((s for s in sizes if s>=load_a*1.25),None)
    curve={"lighting":"B","motor":"C","transformer":"D"}.get(load_type,"C")
    return {"rating_a":rating,"curve":curve}
