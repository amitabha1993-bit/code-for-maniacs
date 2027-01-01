from dataclasses import dataclass, field, asdict
from decimal import Decimal, ROUND_HALF_UP
import csv, json, math
__all__=["money","RateItem","Quote","quote_total","reprice_copper","ra_bill","cable_check","point_wiring_estimate","render_whatsapp_quote"]
def money(x): return float(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
@dataclass
class RateItem:
    description:str; unit:str; qty:float; rate:float; copper_share:float=0.0  # 0..1 portion sensitive to copper
    def amount(self): return money(self.qty*self.rate)
@dataclass
class Quote:
    client:str; project:str; date:str; rate_card_date:str; items:list; gst_pct:float=18.0; validity_days:int=7
    def subtotal(self): return money(sum(i.amount() for i in self.items))
    def gst(self): return money(self.subtotal()*self.gst_pct/100)
    def total(self): return money(self.subtotal()+self.gst())
def quote_total(q): return {"subtotal":q.subtotal(),"gst":q.gst(),"total":q.total()}
def reprice_copper(items, old_copper, new_copper):
    """Re-price only copper-sensitive share when copper price moves."""
    if old_copper<=0: raise ValueError("old_copper must be > 0")
    change=(new_copper-old_copper)/old_copper; out=[]
    for i in items:
        share=min(max(i.copper_share,0),1)
        out.append(RateItem(i.description,i.unit,i.qty,money(i.rate*(1+share*change)),i.copper_share))
    return out
def ra_bill(contract_value, work_done_pct, previous_billed=0, retention_pct=5, tds_pct=1, gst_pct=18, advance_recovery=0):
    gross=money(contract_value*work_done_pct/100)
    this_period=money(gross-previous_billed)
    retention=money(this_period*retention_pct/100); tds=money(this_period*tds_pct/100)
    gst=money(this_period*gst_pct/100)
    net=money(this_period-retention-tds+gst-advance_recovery)
    return {"gross_work_done":gross,"this_period":this_period,"retention":retention,"tds":tds,"gst":gst,"advance_recovery":advance_recovery,"net_payable":net}
def cable_check(load_kw, voltage=230, length_m=30, size_mm2=2.5, pf=0.9, phases=1):
    """Indicative current + voltage drop (Cu resistivity 0.0175 ohm-mm2/m). Not a design sign-off."""
    if phases==1: current=load_kw*1000/(voltage*pf)
    else: current=load_kw*1000/(math.sqrt(3)*voltage*pf)
    r=0.0175/size_mm2  # ohm/m per core
    drop=(2 if phases==1 else math.sqrt(3))*current*r*length_m*pf
    drop_pct=drop/voltage*100
    mcb=[6,10,16,20,25,32,40,50,63,80,100,125]
    suggested=next((m for m in mcb if m>=current*1.25),None)
    return {"current_a":round(current,2),"voltage_drop_v":round(drop,2),"voltage_drop_pct":round(drop_pct,2),
            "within_3pct":drop_pct<=3,"suggested_mcb_a_indicative":suggested,
            "note":"Indicative only. Verify cable ampacity, grouping, temperature, fault level, IS/CEA before installation."}
def point_wiring_estimate(points, rate_per_point, extra_items=None):
    items=[RateItem("Point wiring (concealed, indicative)","point",points,rate_per_point,0.35)]+(extra_items or [])
    return items
def render_whatsapp_quote(q):
    lines=[f"Quotation — {q.project}",f"Client: {q.client}  Date: {q.date}  Rate card: {q.rate_card_date}",""]
    for i in q.items: lines.append(f"- {i.description}: {i.qty} {i.unit} x Rs {i.rate:,.2f} = Rs {i.amount():,.2f}")
    t=quote_total(q)
    lines+=["",f"Subtotal: Rs {t['subtotal']:,.2f}",f"GST {q.gst_pct}%: Rs {t['gst']:,.2f}",f"Total: Rs {t['total']:,.2f}",
            f"Validity: {q.validity_days} days (copper-linked items re-priced after validity).",
            "Payment: 50% advance, balance on completion. Indicative rates; final after site measurement."]
    return "\n".join(lines)
