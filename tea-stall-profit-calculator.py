# Day 81 - 2026-12-26
# Tea Stall Profit Calculator
# Practical everyday tool: cha dokane dine koy cup cha bikri hoy,
# proti cup er dam ar khoroch (cha pata, dudh, chini, gas, cup)
# dile dine ar mashe mot bikri, khoroch ar labh koto hobe hisab
# kore dey - chhoto cha dokan ba rastar pasher stall er malik der
# rojkar hisab rakha shohoj kore. Dam ar khoroch dokan onujayi
# alada hoy, tai nijer ashol hisab tai dite hobe.

import argparse


def tea_stall_profit(cups_per_day, price_per_cup, cost_per_cup,
                     other_daily_cost=0, days_open=30):
    """Dine ar mashe bikri, khoroch ar labh hisab kore dey.

    cups_per_day: dine koy cup cha bikri hoy
    price_per_cup: proti cup er bikri dam taka te
    cost_per_cup: proti cup banate khoroch taka te
    other_daily_cost: dokan vara, current bill er moto rojkar
        onno khoroch taka te (optional)
    days_open: mashe koy din dokan khola thake (default 30)
    """
    if cups_per_day < 0:
        raise ValueError("cup er sonkhya negative hote parbe na")
    if price_per_cup < 0 or cost_per_cup < 0:
        raise ValueError("dam ba khoroch negative hote parbe na")
    if other_daily_cost < 0:
        raise ValueError("onno khoroch negative hote parbe na")
    if days_open <= 0 or days_open > 31:
        raise ValueError("mashe khola din 1 theke 31 er moddhe hote hobe")

    daily_sales = cups_per_day * price_per_cup
    daily_cost = cups_per_day * cost_per_cup + other_daily_cost
    daily_profit = daily_sales - daily_cost
    result = {
        "daily_sales": round(daily_sales, 2),
        "daily_cost": round(daily_cost, 2),
        "daily_profit": round(daily_profit, 2),
        "monthly_profit": round(daily_profit * days_open, 2),
    }
    if price_per_cup > cost_per_cup:
        # Labh shuru korte dine ontoto koy cup bikri lagbe
        import math
        result["break_even_cups"] = math.ceil(
            other_daily_cost / (price_per_cup - cost_per_cup))
    return result


def run_tests():
    # 200 cup, 10 taka dam, 6 taka khoroch, onno khoroch 300
    # bikri 2000, khoroch 1200+300=1500, labh 500, mashe 15000
    r = tea_stall_profit(200, 10, 6, other_daily_cost=300)
    assert r["daily_sales"] == 2000.0, r
    assert r["daily_cost"] == 1500.0, r
    assert r["daily_profit"] == 500.0, r
    assert r["monthly_profit"] == 15000.0, r
    # break-even: 300 / (10-6) = 75 cup
    assert r["break_even_cups"] == 75, r
    # onno khoroch na thakle break-even 0
    r = tea_stall_profit(100, 15, 9)
    assert r["daily_profit"] == 600.0 and r["break_even_cups"] == 0, r
    # mashe 26 din khola: 600 x 26 = 15600
    r = tea_stall_profit(100, 15, 9, days_open=26)
    assert r["monthly_profit"] == 15600.0, r
    # dam khoroch er cheye kom hole break-even nai, labh negative
    r = tea_stall_profit(100, 5, 6)
    assert r["daily_profit"] == -100.0, r
    assert "break_even_cups" not in r, r
    # vul input e error
    for bad in [(-1, 10, 6), (100, -10, 6), (100, 10, 6, 0, 0),
                (100, 10, 6, 0, 32)]:
        try:
            tea_stall_profit(*bad)
            raise AssertionError("error asha uchit chilo: %s" % (bad,))
        except ValueError:
            pass
    print("Sob test pass koreche ✅")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tea Stall Profit Calculator")
    parser.add_argument("--test", action="store_true", help="test chalao")
    args = parser.parse_args()
    if args.test:
        run_tests()
    else:
        # Example: dine 200 cup, cup 10 taka, khoroch 6 taka,
        # dokan vara shoho rojkar onno khoroch 300 taka
        print(tea_stall_profit(200, 10, 6, other_daily_cost=300))
        # Example: dine 350 cup, cup 15 taka, khoroch 9 taka,
        # onno khoroch 500 taka, mashe 26 din khola
        print(tea_stall_profit(350, 15, 9, other_daily_cost=500,
                               days_open=26))
