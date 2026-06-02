import QuantLib as ql

calculation_date = ql.Date(2, 6, 2026)
ql.Settings.instance().evaluationDate = calculation_date

calendar = ql.UnitedStates(ql.UnitedStates.GovernmentBond)
day_count = ql.ActualActual(ql.ActualActual.ISDA)
settlement_days = 2
face_value = 100

issue_date = ql.Date(1, 12, 2021)      # placeholder if exact issue date unknown
maturity_date = ql.Date(1, 12, 2029)

coupon_rate = 0.05
clean_price = 44.84
frequency = ql.Semiannual

schedule = ql.Schedule(
    issue_date,
    maturity_date,
    ql.Period(frequency),
    calendar,
    ql.Unadjusted,
    ql.Unadjusted,
    ql.DateGeneration.Backward,
    False
)

bond = ql.FixedRateBond(
    settlement_days,
    face_value,
    schedule,
    [coupon_rate],
    day_count
)

curve_dates = [
    calculation_date,
    calendar.advance(calculation_date, ql.Period(6, ql.Months)),
    calendar.advance(calculation_date, ql.Period(1, ql.Years)),
    calendar.advance(calculation_date, ql.Period(2, ql.Years)),
    calendar.advance(calculation_date, ql.Period(3, ql.Years)),
    calendar.advance(calculation_date, ql.Period(5, ql.Years)),
]

zero_rates = [
    0.0379,
    0.0379,
    0.0379,
    0.0398,
    0.0406,
    0.0415,
]

zero_curve = ql.ZeroCurve(
    curve_dates,
    zero_rates,
    day_count,
    calendar
)

yield_curve_handle = ql.YieldTermStructureHandle(zero_curve)

z_spread = ql.BondFunctions.zSpread(
    bond,
    ql.BondPrice(clean_price, ql.BondPrice.Clean),
    yield_curve_handle.currentLink(),
    day_count,
    ql.Compounded,
    frequency,
    calculation_date
)

print("Hertz Z-Spread Demo")
print("-------------------")
print(f"Clean Price: {clean_price}")
print(f"Coupon: {coupon_rate * 100:.2f}%")
print(f"Maturity: {maturity_date}")
print(f"Z-Spread: {z_spread * 10000:.2f} bps")
print(f"Z-Spread: {z_spread * 100:.2f}%")