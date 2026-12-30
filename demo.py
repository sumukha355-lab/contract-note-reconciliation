"""Offline showcase using fictional inputs. Run with Python 3.11 or later."""
import csv
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

def dec(value):
    return Decimal(str(value))

def money(value):
    return value.quantize(dec("0.01"), rounding=ROUND_HALF_UP)

def gross(trade):
    return dec(trade["quantity"]) * dec(trade["rate"])

def compare(actual, expected_value, tolerance, issue=None):
    difference = money(actual - expected_value) if actual is not None and expected_value is not None else None
    status = ("Missing information" if actual is None else issue or
              ("Missing information" if difference is None else "Matched" if not difference else
               "Within tolerance" if abs(difference) <= tolerance else "Review required"))
    return difference, status

def demo():
    with Path(__file__).with_name("sample.csv").open(encoding="utf8", newline="") as source:
        rows = list(csv.DictReader(source))

    print("Trade|Expected INR|Variance|Decision")
    for r in rows:
        actual = dec(r["reported_gross"]) if r["reported_gross"] else None
        expected = money(gross(r))
        diff, status = compare(actual, expected, dec("0.05"))
        variance = "Missing" if diff is None else f"{diff:+.2f}"
        print(f'{r["reference"]}|{expected:,.2f}|{variance}|{status}')


if __name__ == "__main__":
    demo()
