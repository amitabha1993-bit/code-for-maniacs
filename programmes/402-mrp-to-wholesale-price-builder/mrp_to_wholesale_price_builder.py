"""402 MRP to Wholesale Price Builder.

Builds a price chain backwards from MRP: retailer margin, distributor margin, GST removal, down to ex-factory price.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def price_chain(mrp, retailer_margin_pct, distributor_margin_pct, gst_rate_pct):
    retailer_price = mrp*(1-retailer_margin_pct/100)
    distributor_price = retailer_price*(1-distributor_margin_pct/100)
    ex_factory_incl_gst = distributor_price
    ex_factory_base = ex_factory_incl_gst*100/(100+gst_rate_pct)
    return {"mrp":mrp,"retailer_buy_price":round(retailer_price,2),
            "distributor_buy_price":round(distributor_price,2),
            "ex_factory_base_ex_gst":round(ex_factory_base,2),
            "gst_amount":round(ex_factory_incl_gst-ex_factory_base,2)}
