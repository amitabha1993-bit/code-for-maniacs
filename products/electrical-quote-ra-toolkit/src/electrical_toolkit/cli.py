import argparse, json
from .core import *
def main():
    p=argparse.ArgumentParser(prog="electrical-toolkit"); s=p.add_subparsers(dest="cmd",required=True)
    c=s.add_parser("cable"); c.add_argument("--kw",type=float,required=True); c.add_argument("--length",type=float,default=30); c.add_argument("--size",type=float,default=2.5); c.add_argument("--phases",type=int,default=1); c.add_argument("--voltage",type=float,default=230)
    r=s.add_parser("ra"); r.add_argument("--contract",type=float,required=True); r.add_argument("--done-pct",type=float,required=True); r.add_argument("--previous",type=float,default=0)
    d=s.add_parser("demo")
    a=p.parse_args()
    if a.cmd=="cable": print(json.dumps(cable_check(a.kw,a.voltage,a.length,a.size,phases=a.phases),indent=2))
    elif a.cmd=="ra": print(json.dumps(ra_bill(a.contract,a.done_pct,a.previous),indent=2))
    else:
        items=point_wiring_estimate(40,850,[RateItem("DB 8-way with MCBs","nos",1,6500,0.1)])
        q=Quote("Demo Client","2BHK flat wiring","2027-01-01","2027-01-01",items)
        print(render_whatsapp_quote(q)); print(json.dumps(ra_bill(q.total(),50),indent=2))
if __name__=="__main__": main()
