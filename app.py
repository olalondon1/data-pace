"""Estimate the daily allowance left on a metered data plan."""
import argparse
from datetime import date
from decimal import Decimal, ROUND_FLOOR


def budget(cap, used, start, today, renewal):
    if not start <= today < renewal:
        raise ValueError("Require start <= today < renewal")
    if any(not n.is_finite() or n < 0 for n in (cap, used)) or not cap:
        raise ValueError("Use a positive cap and nonnegative usage in GB")
    elapsed = (today - start).days
    left = (renewal - today).days
    remaining = max(Decimal(0), cap - used)
    allowance = (remaining / left).quantize(Decimal("0.01"), rounding=ROUND_FLOOR)
    forecast = used * (elapsed + left) / elapsed if elapsed else None
    return remaining, allowance, forecast


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("cap", "used", "start", "today", "renewal"):
        p.add_argument(name)
    a = p.parse_args()
    try:
        remaining, daily, estimate = budget(Decimal(a.cap), Decimal(a.used),
            *map(date.fromisoformat, (a.start, a.today, a.renewal)))
        print(f"Remaining: {remaining} GB | Daily target: {daily} GB")
        if estimate is not None:
            print(f"Projected usage: {estimate:.2f} GB | Over cap: {max(0, estimate - Decimal(a.cap)):.2f} GB")
        else:
            print("Forecast available after one full day")
    except (ValueError, ArithmeticError) as exc:
        p.error(str(exc))
