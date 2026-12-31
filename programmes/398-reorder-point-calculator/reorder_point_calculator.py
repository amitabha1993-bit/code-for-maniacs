"""398 Reorder Point Calculator.

Reorder point and suggested order quantity from daily demand, lead time, safety stock, on-hand and on-order quantities.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def reorder_point(avg_daily_demand, lead_time_days, safety_stock=0, on_hand=0, on_order=0,
                  target_cover_days=30):
    rop = avg_daily_demand*lead_time_days+safety_stock
    position = on_hand+on_order
    order_qty = max(0, round(avg_daily_demand*target_cover_days+safety_stock-position))
    return {"reorder_point":round(rop,2),"stock_position":position,
            "needs_reorder":position <= rop,"suggested_order_qty":order_qty}
