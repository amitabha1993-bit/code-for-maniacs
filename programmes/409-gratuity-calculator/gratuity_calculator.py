"""409 Gratuity Calculator.

Gratuity = 15/26 x last drawn basic+DA x years of service (rounded years, 5-year eligibility, illustrative Rs.20 lakh cap).

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def gratuity(last_basic_plus_da, years_of_service, cap=2000000):
    eligible = years_of_service >= 5
    rounded_years = int(years_of_service)+(1 if years_of_service % 1 > 0.5 else 0)
    amount = round(15/26*last_basic_plus_da*rounded_years,2) if eligible else 0.0
    return {"eligible":eligible,"rounded_years":rounded_years,
            "gratuity":min(amount, cap),"capped":amount > cap}
