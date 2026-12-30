"""BMI Calculator - original, stdlib only."""
def bmi(weight_kg,height_m):
    v=weight_kg/(height_m**2)
    cat='underweight' if v<18.5 else 'normal' if v<25 else 'overweight' if v<30 else 'obese'
    return round(v,1),cat
