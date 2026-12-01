#!/usr/bin/env python3
"""Unit economics and a month-by-month projection for a value ladder.

Reads a JSON file (default tai/numbers.json) and prints a Markdown report:
per-rung margins, customer value vs acquisition cost, a monthly projection,
break-even month and the most cash needed. Standard library only.

Usage:
  python3 numbers.py [path/to/numbers.json] [--out tai/numbers.md] [--months 12]
  python3 numbers.py --example     # print an example numbers.json

Every number comes from the input file. Nothing is invented here.
Optional per monthly product: "existing_customers" (subscribers you already have).
"""
import argparse
import json
import sys

EXAMPLE = {
    "currency": "USD",
    "months": 12,
    "startup_costs": 1500,
    "fixed_costs_monthly": 400,
    "payment_fee_pct": 3.5,
    "growth_monthly_pct": 10,
    "products": [
        {"name": "Starter guide", "billing": "one-time", "price": 19,
         "variable_cost": 0, "new_per_month": 40, "cac": 6},
        {"name": "Group coaching", "billing": "monthly", "price": 97,
         "variable_cost": 10, "new_per_month": 6, "churn_monthly_pct": 12, "cac": 45,
         "existing_customers": 0},
        {"name": "1:1 intensive", "billing": "one-time", "price": 1500,
         "variable_cost": 150, "new_per_month": 1, "cac": 0},
    ],
    "notes": "Assumptions: 2% of guide buyers join coaching; 1 in 6 coaching members books the intensive.",
}


def ratio_text(r):
    return f"{r:.2f}x" if r < 10 else f"{r:.1f}x"


def money(x, cur):
    sign = "-" if x < 0 else ""
    return f"{sign}{cur} {abs(x):,.0f}"


def load(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except FileNotFoundError:
        sys.exit(f"No file at {path}. Run with --example to see the format.")
    except json.JSONDecodeError as e:
        sys.exit(f"{path} is not valid JSON: {e}")
    problems = []
    if not data.get("products"):
        problems.append("'products' is missing or empty")
    for i, p in enumerate(data.get("products", []), 1):
        for key in ("name", "billing", "price", "new_per_month"):
            if key not in p:
                problems.append(f"product {i} is missing '{key}'")
        if p.get("billing") not in ("one-time", "monthly"):
            problems.append(f"product {i}: billing must be 'one-time' or 'monthly'")
        if p.get("billing") == "monthly" and not p.get("churn_monthly_pct"):
            problems.append(f"product {i} ({p.get('name')}): monthly billing needs churn_monthly_pct above 0")
    if problems:
        sys.exit("Fix numbers.json:\n- " + "\n- ".join(problems))
    return data


def analyse(d, months_override=None):
    cur = d.get("currency", "USD")
    months = int(months_override or d.get("months", 12))
    fee = d.get("payment_fee_pct", 0) / 100
    growth = d.get("growth_monthly_pct", 0) / 100
    fixed = d.get("fixed_costs_monthly", 0)
    startup = d.get("startup_costs", 0)

    rungs = []
    for p in d["products"]:
        price = p["price"]
        var = p.get("variable_cost", 0)
        cac = p.get("cac", 0)
        net = price * (1 - fee) - var  # gross profit per sale, or per subscriber-month
        if p["billing"] == "monthly":
            churn = p["churn_monthly_pct"] / 100
            life = 1 / churn  # expected months a subscriber stays
            value = net * life
        else:
            life = None
            value = net
        rungs.append({
            "name": p["name"], "billing": p["billing"], "price": price, "net": net,
            "margin_pct": (net / price * 100) if price else 0, "life": life,
            "value": value, "cac": cac,
            "ratio": (value / cac) if cac else None,
            "payback": (cac / net) if (cac and net > 0) else None,
            "new": p["new_per_month"], "churn": p.get("churn_monthly_pct", 0) / 100,
            "existing": p.get("existing_customers", 0),
        })

    rows, cash, low, breakeven = [], -startup, -startup, None
    # Subscribers the business already has (no acquisition cost; they churn like everyone else).
    active = {r["name"]: float(r["existing"]) for r in rungs if r["billing"] == "monthly"}
    for m in range(1, months + 1):
        scale = (1 + growth) ** (m - 1)
        revenue = var_cost = acq = 0.0
        for r, p in zip(rungs, d["products"]):
            new = r["new"] * scale
            acq += new * r["cac"]
            if r["billing"] == "monthly":
                active[r["name"]] = active[r["name"]] * (1 - r["churn"]) + new
                units = active[r["name"]]
            else:
                units = new
            revenue += units * r["price"]
            var_cost += units * (p.get("variable_cost", 0) + r["price"] * fee)
        profit = revenue - var_cost - acq - fixed
        cash += profit
        low = min(low, cash)
        if breakeven is None and profit >= 0:
            breakeven = m
        rows.append((m, revenue, var_cost, acq, fixed, profit, cash))
    return {"cur": cur, "months": months, "rungs": rungs, "rows": rows,
            "breakeven": breakeven, "cash_needed": -low if low < 0 else 0,
            "startup": startup, "notes": d.get("notes", "")}


def report(a):
    cur = a["cur"]
    out = ["# Numbers", "", "Generated by numbers.py from tai/numbers.json. "
           "Every figure follows from the inputs; change the inputs, not this file.", ""]
    if a["notes"]:
        out += [f"Inputs note: {a['notes']}", ""]

    out += ["## Each rung", "",
            "| Rung | Billing | Price | Gross profit per sale/month | Margin | Customer value | Acquisition cost | Value : cost | Payback |",
            "|---|---|---|---|---|---|---|---|---|"]
    for r in a["rungs"]:
        life = f" (~{r['life']:.1f} mo)" if r["life"] else ""
        ratio = ratio_text(r['ratio']) if r["ratio"] is not None else "n/a"
        payback = (f"{r['payback']:.1f} {'months' if r['billing'] == 'monthly' else 'sales'}"
                   if r["payback"] is not None else "n/a")
        out.append(f"| {r['name']} | {r['billing']} | {money(r['price'], cur)} | {money(r['net'], cur)} | "
                   f"{r['margin_pct']:.0f}% | {money(r['value'], cur)}{life} | {money(r['cac'], cur)} | {ratio} | {payback} |")

    out += ["", f"## Month by month ({a['months']} months)", "",
            "| Month | Revenue | Delivery + fees | Acquisition | Fixed | Profit | Cash position |",
            "|---|---|---|---|---|---|---|"]
    for m, rev, var, acq, fix, prof, cash in a["rows"]:
        out.append(f"| {m} | {money(rev, cur)} | {money(var, cur)} | {money(acq, cur)} | "
                   f"{money(fix, cur)} | {money(prof, cur)} | {money(cash, cur)} |")
    total_rev = sum(r[1] for r in a["rows"])
    total_profit = sum(r[5] for r in a["rows"])

    checks = []
    for r in a["rungs"]:
        checks.append((r["net"] > 0, f"{r['name']}: each sale earns gross profit ({money(r['net'], cur)})"))
        if r["ratio"] is not None:
            checks.append((r["ratio"] >= 3, f"{r['name']}: customer value is at least 3x acquisition cost ({ratio_text(r['ratio'])})"))
    checks.append((a["breakeven"] is not None,
                   f"Monthly profit turns positive within {a['months']} months"
                   + (f" (month {a['breakeven']})" if a["breakeven"] else "")))
    checks.append((total_profit > 0, f"Total profit over the period is positive ({money(total_profit, cur)})"))

    out += ["", "## Summary", "",
            f"- Revenue over {a['months']} months: {money(total_rev, cur)}",
            f"- Profit over {a['months']} months: {money(total_profit, cur)}",
            f"- First month with a profit: {('month ' + str(a['breakeven'])) if a['breakeven'] else 'not reached'}",
            f"- Most cash needed (startup costs plus losses before profit): {money(a['cash_needed'], cur)}",
            *[f"- {r['name']}: subscriptions level off near {r['new'] / r['churn']:.0f} customers "
              f"(new per month ÷ monthly cancellation rate), about {money(r['new'] / r['churn'] * r['price'], cur)} a month in revenue, "
              f"unless new sales grow" for r in a["rungs"] if r["billing"] == "monthly"],
            "", "## Checks", ""]
    for ok, text in checks:
        out.append(f"- {'PASS' if ok else 'FAIL'}: {text}")
    out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", nargs="?", default="tai/numbers.json")
    ap.add_argument("--out", help="write the report to this file as well as printing it")
    ap.add_argument("--months", type=int, help="override the number of months")
    ap.add_argument("--example", action="store_true", help="print an example numbers.json and exit")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    text = report(analyse(load(args.path), args.months))
    if args.out:
        with open(args.out, "w") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
