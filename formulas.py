"""Standalone Serenda Tools examples. Decimal inputs are accepted as strings."""
from decimal import Decimal, ROUND_CEILING

CENT = Decimal("0.01")


def nonnegative(value):
    number = Decimal(str(value))
    if not number.is_finite() or number < 0:
        raise ValueError("expected a finite nonnegative number")
    return number


def round_up_cent(value):
    return value.quantize(CENT, rounding=ROUND_CEILING)


def floor_price(cost, fee_pct, target_profit=0):
    """Minimum final price when the fee is a percent of the final price."""
    rate = nonnegative(fee_pct) / 100
    if rate >= 1:
        raise ValueError("fee must be less than 100%")
    return round_up_cent((nonnegative(cost) + nonnegative(target_profit)) / (1 - rate))


def weighted_split(total, weights):
    """Return individual amounts, with any whole cents distributed by remainder."""
    cents = nonnegative(total) * 100
    weights = [nonnegative(weight) for weight in weights]
    if cents != int(cents):
        raise ValueError("total must be in whole cents")
    if not weights or not sum(weights):
        raise ValueError("at least one weight must be positive")
    raw = [cents * weight / sum(weights) for weight in weights]
    assigned = [int(share) for share in raw]
    by_remainder = sorted(range(len(weights)), key=lambda i: raw[i] - assigned[i], reverse=True)
    for i in by_remainder[:int(cents) - sum(assigned)]:
        assigned[i] += 1
    return [Decimal(c) * CENT for c in assigned]


def hourly_rate(owner_pay, overhead, billable_hours):
    hours = nonnegative(billable_hours)
    if not hours:
        raise ValueError("billable hours must be positive")
    return round_up_cent((nonnegative(owner_pay) + nonnegative(overhead)) / hours)


def reorder_point(daily_demand, lead_time_days, safety_stock):
    level = nonnegative(daily_demand) * nonnegative(lead_time_days) + nonnegative(safety_stock)
    return int(level.to_integral_value(rounding=ROUND_CEILING))


def break_even_units(fixed_cost, price_per_unit, variable_cost):
    contribution = nonnegative(price_per_unit) - nonnegative(variable_cost)
    if contribution <= 0:
        raise ValueError("contribution per unit must be positive")
    return int((nonnegative(fixed_cost) / contribution).to_integral_value(rounding=ROUND_CEILING))
