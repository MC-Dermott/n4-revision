"""National 4 Finance: pay, budgets, deals, interest and loans, appreciation and depreciation."""
import math
import random

from . import kit as K
from .kit import *
from .numeracy import NAMES, name


# =============================================================== Wages and payslips

def wage_basic():
    kind = pick(["week", "annual", "weekly_from_annual"])
    if kind == "week":
        rate = random.choice([8.6, 9.5, 10.4, 11, 12.5, 13.2, 9.25, 10.75])
        hrs = random.randint(12, 40)
        if K.NC:
            rate, hrs = random.choice([8, 9, 10, 12]), random.choice([10, 20, 30, 40])
        job = pick(["shop assistant", "cleaner", "waiter", "mechanic", "joiner", "care worker"])
        ans = rnd(rate * hrs)
        return Q(f"A {job} earns {money2(rate)} an hour. They work {hrs} hours in one week. How much do they earn?", ans,
                 [(f"Pay = rate × hours: {fnum(rate)} × {hrs}", ans)], [f"{money2(rate)} × {hrs} = <strong>{money2(ans)}</strong>"],
                 [(rnd(rate + hrs), "you added. Multiply the rate by the hours.")])
    sal = random.choice([18000, 21600, 24000, 26400, 28800, 30000, 33000, 36000, 39600, 42000, 45000])
    if kind == "annual":
        ans = rnd(sal / 12)
        return Q(f"{name()}'s salary is {money(sal)} a year. How much is that each month? (to the nearest penny)", ans,
                 [("There are 12 months in a year. Divide by 12", ans)], [f"{money(sal)} ÷ 12 = <strong>{money2(ans)}</strong>"],
                 [(rnd(sal / 52), "a year has 12 months. Divide by 12 for monthly pay."), (rnd(sal * 12), "divide by 12, don't multiply.")])
    ans = rnd(sal / 52)
    return Q(f"{name()}'s salary is {money(sal)} a year. How much is that each week? (to the nearest penny)", ans,
             [("There are 52 weeks in a year. Divide by 52", ans)], [f"{money(sal)} ÷ 52 = <strong>{money2(ans)}</strong>"],
             [(rnd(sal / 12), "a year has 52 weeks. Divide by 52 for weekly pay.")])


def wage_overtime():
    rate = random.choice([8, 9, 10, 11, 12, 14, 15])
    base = random.choice([30, 35, 36, 40, 100, 140, 160])
    ot = random.choice([4, 5, 6, 8, 10, 15])
    mult, label = pick([(1.5, "time and a half"), (2, "double time")])
    basic = rate * base
    otpay = rnd(rate * mult * ot)
    total = rnd(basic + otpay)
    per = "this week" if base <= 40 else "this month"
    return Q(f"{name()} earns {money2(rate)} an hour. {per.capitalize()} they work {base} normal hours and {ot} hours of overtime at {label}. What is their total pay {per}?", total,
             [(f"Basic pay: {base} × {rate}", basic), (f"Overtime rate: {rate} × {fnum(mult)}", rate * mult), (f"Overtime pay: {fnum(rate * mult)} × {ot}", otpay), ("Total pay", total)],
             [f"Basic pay = {base} × {money2(rate)} = {money2(basic)}", f"Overtime rate = {money2(rate)} × {fnum(mult)} = {money2(rate * mult)} an hour",
              f"Overtime pay = {money2(rate * mult)} × {ot} = {money2(otpay)}", f"Total = {money2(basic)} + {money2(otpay)} = <strong>{money2(total)}</strong>"],
             [(rnd(rate * (base + ot)), "overtime is paid at a higher rate. Work out the overtime rate first."), (otpay, "that is only the overtime. Add the basic pay.")])


def payslip():
    sal = random.choice([24000, 27600, 30000, 33000, 36000, 40800])
    gross = rnd(sal / 12)
    tax = rnd(gross * random.choice([0.1, 0.12, 0.14, 0.15]))
    ni = rnd(gross * random.choice([0.06, 0.07, 0.08]))
    pen = rnd(gross * random.choice([0.03, 0.04, 0.05]))
    ded = rnd(tax + ni + pen)
    net = rnd(gross - ded)
    grid = table([["Payslip", ""], ["Annual salary", money(sal)], ["Gross monthly pay", "?"], ["Tax", money2(tax)], ["National Insurance", money2(ni)], ["Pension", money2(pen)], ["Total deductions", "?"], ["Net pay", "?"]])
    return Multi(f"{name()}'s payslip is shown. Some of it is missing.{grid}", [
        ("(a)", Q("Work out the gross monthly pay.", gross, [], [f"{money(sal)} ÷ 12 = {money2(gross)}"], [(sal, "that is the annual salary. Divide by 12.")])),
        ("(b)", Q("Work out the total deductions.", ded, [], [f"{money2(tax)} + {money2(ni)} + {money2(pen)} = {money2(ded)}"], [])),
        ("(c)", Q("Work out the net pay.", net, [], [f"Net pay = gross − deductions", f"{money2(gross)} − {money2(ded)} = {money2(net)}"], [(gross, "that is the gross pay. Take off the deductions to get net pay.")]))])


def commission():
    base = random.choice([800, 900, 1000, 1200, 1500])
    sales = random.choice([4000, 5000, 6500, 8000, 10000, 12500])
    pc = random.choice([2, 3, 4, 5, 8])
    com = rnd(sales * pc / 100)
    return Q(f"{name()} sells cars. Each month they get a basic pay of {money(base)} plus {pc}% commission on their sales. Last month they sold {money(sales)} of cars. How much did they get paid altogether?", base + com,
             [(f"Commission: {pc}% of {money(sales)}", com), ("Add the basic pay", base + com)],
             [f"{pc}% of {money(sales)} = {money2(com)}", f"Total = {money(base)} + {money2(com)} = <strong>{money2(base + com)}</strong>"],
             [(com, "that is only the commission. Add the basic pay.")])


# =============================================================== Budgeting

def budget_total():
    names = [("Mortgage", 600, 800), ("Gas and electricity", 90, 160), ("Council tax", 110, 190), ("Phone and broadband", 35, 70), ("Insurance", 40, 90), ("Food", 250, 400),
             ("Petrol", 80, 170), ("Clothes", 40, 120), ("Savings", 50, 150)]
    rows = random.sample(names, random.randint(5, 7))
    amts = [random.randrange(lo, hi + 1, 5) for _, lo, hi in rows]
    total = sum(amts)
    income = random.randrange(total + 100, total + 800, 10)
    grid = table([["Spending", "Monthly cost"]] + [[n, money(a)] for (n, _, _), a in zip(rows, amts)])
    return Multi(f"The {pick(['Murray', 'Campbell', 'Reid', 'Ahmed', 'Kerr'])} family budget is shown. Their monthly income is {money(income)}.{grid}", [
        ("(a)", Q("What is the total monthly spending?", total, [], [" + ".join(str(a) for a in amts) + f" = {money(total)}"], [])),
        ("(b)", Q("How much money is left over each month?", income - total, [], [f"{money(income)} − {money(total)} = {money(income - total)}"], [(total, "that is the spending. Take it away from the income.")]))])


def savings_goal():
    goal = random.choice([300, 450, 600, 800, 1200, 1500, 2400])
    save = random.choice([40, 50, 60, 75, 80, 100, 120])
    months = math.ceil(goal / save)
    thing = pick(["a bike", "a holiday", "a games console", "a laptop", "a guitar"])
    return Q(f"{name()} wants to save {money(goal)} for {thing}. They save {money(save)} each month. How many months will it take?", months,
             [(f"Divide: {goal} ÷ {save}", rnd(goal / save, 2)), ("Round UP to the next whole month", months)],
             [f"{goal} ÷ {save} = {fnum(goal / save)}", f"After {months - 1} months they do not have enough, so they need <strong>{months} months</strong>."] if goal % save else [f"{goal} ÷ {save} = <strong>{months} months</strong>"],
             [(math.floor(goal / save), "you must round up. After that many months they still do not have enough.")] if goal % save else [])


def yearly_cost():
    kind = pick(["week", "month", "day"])
    if kind == "week":
        w = random.choice([6.5, 12.5, 14.25, 17.8, 9.99, 22.5])
        what = pick(["a gym membership", "a bus pass", "a magazine delivery", "a phone contract"])
        return Q(f"{what.capitalize()} costs {money2(w)} each week. How much is that in a year (52 weeks)?", rnd(w * 52),
                 [("Multiply by 52", rnd(w * 52))], [f"{money2(w)} × 52 = <strong>{money2(w * 52)}</strong>"], [(rnd(w * 12), "a year has 52 weeks.")])
    if kind == "month":
        m = random.choice([14.99, 24.5, 32, 45.75, 18.25, 60])
        return Q(f"A streaming and phone deal costs {money2(m)} each month. How much does it cost in a year?", rnd(m * 12), [("Multiply by 12", rnd(m * 12))],
                 [f"{money2(m)} × 12 = <strong>{money2(m * 12)}</strong>"], [(rnd(m * 52), "a year has 12 months.")])
    d = random.choice([1.2, 1.5, 2.25, 3.4, 0.8])
    return Q(f"{name()} spends {money2(d)} a day on the bus. How much is that in a 30-day month?", rnd(d * 30), [("Multiply by 30", rnd(d * 30))],
             [f"{money2(d)} × 30 = <strong>{money2(d * 30)}</strong>"], [(rnd(d * 7), "you want 30 days, not 7.")])


# =============================================================== Deals

def holiday_cost():
    ad, ch = random.choice([(2, 1), (2, 2), (1, 2), (2, 0)])
    if ch == 0:
        ch = 1
    nbag = ad + ch
    A_ad, A_ch, A_bag = random.choice([320, 340, 348, 360]), random.choice([240, 265, 280]), random.choice([15, 18, 20])
    B_p, B_bag, B_pc = random.choice([360, 380, 385, 400]), random.choice([5, 6, 8]), random.choice([10, 15, 20])
    C_ad, C_ch, C_pc = random.choice([380, 390, 400]), random.choice([320, 354, 360]), random.choice([10, 15])
    costA = ad * A_ad + ch * A_ch + nbag * A_bag
    costB = rnd(ad * B_p + ch * B_p * (1 - B_pc / 100) + nbag * B_bag)
    costC = rnd((ad * C_ad + ch * C_ch) * (1 - C_pc / 100))
    costs = {"A": costA, "B": costB, "C": costC}
    if sorted(costs.values())[0] + 5 > sorted(costs.values())[1]:
        raise Skip
    best = min(costs, key=costs.get)
    grid = table([["", "Company A", "Company B", "Company C"],
                  ["Adult", money(A_ad), money(B_p), money(C_ad)], ["Child", money(A_ch), f"{B_pc}% off the adult price", money(C_ch)],
                  ["Each bag", money(A_bag), money(B_bag), "Free"], ["Special offer", "No offer", "No offer", f"{C_pc}% off the total"]])
    ctx = f"{name()}'s family ({ad} adult{'s' if ad > 1 else ''} and {ch} child{'ren' if ch > 1 else ''}) are booking a holiday. They take {nbag} bags. Three companies give a price for 7 nights.{grid}"
    return Multi(ctx, [
        ("(a)", Q("Work out the total cost with Company A.", costA, [], [f"{ad} adults: {ad} × {money(A_ad)} = {money(ad * A_ad)}", f"{ch} child: {ch} × {money(A_ch)} = {money(ch * A_ch)}", f"{nbag} bags: {nbag} × {money(A_bag)} = {money(nbag * A_bag)}", f"Total = <strong>{money(costA)}</strong>"], [])),
        ("(b)", Q("Work out the total cost with Company B.", costB, [], [f"Child price = {money(B_p)} − {B_pc}% = {money2(B_p * (1 - B_pc / 100))}", f"Adults {money(ad * B_p)} + children {money2(ch * B_p * (1 - B_pc / 100))} + bags {money(nbag * B_bag)}", f"Total = <strong>{money2(costB)}</strong>"], [])),
        ("(c)", Q("Work out the total cost with Company C.", costC, [], [f"Before the offer: {ad} × {money(C_ad)} + {ch} × {money(C_ch)} = {money(ad * C_ad + ch * C_ch)}", f"Take off {C_pc}%: <strong>{money2(costC)}</strong>"], [])),
        ("(d)", Q("Which company is cheapest?", f"Company {best}", [], [f"A = {money2(costA)}, B = {money2(costB)}, C = {money2(costC)}", f"The cheapest is <strong>Company {best}</strong>."], opts=["Company A", "Company B", "Company C"]))])


def deposit_payments():
    cash = random.choice([300, 450, 600, 799, 850, 1200])
    n = random.choice([6, 10, 12, 18, 24])
    dep = random.choice([20, 40, 50, 60, 100, 150])
    pay = rnd(random.uniform(cash * 0.9 - dep, cash * 1.15 - dep) / n, 2)
    total = rnd(dep + n * pay)
    item = pick(["sofa", "laptop", "washing machine", "drum kit", "TV"])
    return Multi(f"A {item} costs {money(cash)} cash. In a shop it can be bought on hire purchase: a deposit of {money(dep)} and {n} monthly payments of {money2(pay)}.", [
        ("(a)", Q("What is the total hire purchase price?", total, [(f"All the monthly payments: {n} × {fnum(pay)}", rnd(n * pay))], [f"{n} × {money2(pay)} = {money2(n * pay)}", f"{money(dep)} + {money2(n * pay)} = {money2(total)}"], [(rnd(n * pay), "do not forget to add the deposit.")])),
        ("(b)", Q(f"How much more is that than the cash price?", rnd(total - cash) if total >= cash else rnd(cash - total), [], [f"{money2(total)} − {money(cash)} = {money2(abs(total - cash))}"] if total >= cash else [f"{money(cash)} − {money2(total)} = {money2(cash - total)}", "(It is actually less than the cash price.)"], []))])


def which_deal():
    for _ in range(50):
        d1, d2 = random.choice([100, 150, 200, 50]), random.choice([100, 150, 200, 50])
        n = random.choice([6, 10, 12])
        p1, p2 = rnd(random.uniform(40, 80), 2), rnd(random.uniform(40, 80), 2)
        t1, t2 = rnd(d1 + n * p1), rnd(d2 + n * p2)
        if abs(t1 - t2) > 8:
            break
    else:
        raise Skip
    best = "Shop A" if t1 < t2 else "Shop B"
    return Q(f"Two shops sell the same TV. {b('Shop A:')} deposit {money(d1)} and {n} payments of {money2(p1)}. {b('Shop B:')} deposit {money(d2)} and {n} payments of {money2(p2)}. Which shop is cheaper?", best,
             [("Total cost at Shop A", t1), ("Total cost at Shop B", t2)],
             [f"Shop A: {money(d1)} + {n} × {money2(p1)} = {money2(t1)}", f"Shop B: {money(d2)} + {n} × {money2(p2)} = {money2(t2)}", f"<strong>{best}</strong> is cheaper."], opts=["Shop A", "Shop B"])


def best_buy():
    kind = pick(["g", "ml", "pack"])
    unit, big = {"g": ("g", True), "ml": ("ml", True), "pack": ("", False)}[kind]
    item = {"g": pick(["cereal", "rice", "pasta", "sugar"]), "ml": pick(["orange juice", "shampoo", "milk", "washing liquid"]), "pack": pick(["pens", "batteries", "eggs", "yoghurts"])}[kind]
    for _ in range(80):
        q1 = random.choice([250, 400, 500, 600] if kind != "pack" else [4, 6, 8, 10])
        q2 = q1 * random.choice([1.5, 2, 3]) if kind != "pack" else q1 * random.choice([2, 3])
        q2 = int(q2)
        c1 = rnd(random.uniform(0.9, 3.5), 2)
        c2 = rnd(c1 * (q2 / q1) * random.choice([0.88, 0.95, 1.05, 1.1]), 2)
        u1, u2 = c1 / q1, c2 / q2
        if abs(u1 - u2) / max(u1, u2) > 0.03:
            break
    else:
        raise Skip
    best = "Pack A" if u1 < u2 else "Pack B"
    per = 100 if kind != "pack" else 1
    lab = f"per 100 {unit}" if per == 100 else "each"
    f = lambda c, q: rnd(c / q * per, 3 if per == 1 else 2)
    return Q(f"{b('Pack A:')} {q1} {unit} {item} for {money2(c1)}. {b('Pack B:')} {q2} {unit} {item} for {money2(c2)}. Which pack is better value?".replace("  ", " "), best,
             [(f"Pack A cost {lab}", f(c1, q1)), (f"Pack B cost {lab}", f(c2, q2))],
             [f"Pack A: {money2(c1)} ÷ {q1}{' × 100' if per == 100 else ''} = {fnum(f(c1, q1), 3)}", f"Pack B: {money2(c2)} ÷ {q2}{' × 100' if per == 100 else ''} = {fnum(f(c2, q2), 3)}", f"Lower cost {lab} is better value: <strong>{best}</strong>"], opts=["Pack A", "Pack B"])


# =============================================================== Interest and loans

def simple_interest():
    p = random.choice([500, 800, 1000, 1500, 2000, 2500, 4000, 5000])
    r = random.choice([1.5, 2, 2.5, 3, 4, 5])
    t = random.randint(2, 5)
    if K.NC:
        p, r, t = random.choice([500, 1000, 2000]), random.choice([1, 2, 5, 10]), random.randint(2, 4)
    yr = rnd(p * r / 100)
    I = rnd(yr * t)
    if random.random() < 0.5:
        return Q(f"{name()} puts {money(p)} in a savings account. It pays {fnum(r)}% simple interest each year. How much interest is earned in {t} years?", I,
                 [(f"Interest for 1 year: {fnum(r)}% of {money(p)}", yr), (f"Multiply by {t} years", I)],
                 [f"1 year: {fnum(r)}% of {money(p)} = {money2(yr)}", f"{t} years: {money2(yr)} × {t} = <strong>{money2(I)}</strong>"],
                 [(yr, f"that is the interest for 1 year only. Multiply by {t}."), (rnd(p + I), "that is the total in the account. The question asks for the interest.")])
    return Q(f"{name()} puts {money(p)} in a savings account. It pays {fnum(r)}% simple interest each year. How much is in the account after {t} years?", p + I,
             [(f"Interest for 1 year: {fnum(r)}% of {money(p)}", yr), (f"Interest for {t} years", I), ("Add on the money put in", p + I)],
             [f"1 year: {money2(yr)}", f"{t} years: {money2(yr)} × {t} = {money2(I)}", f"Total = {money(p)} + {money2(I)} = <strong>{money2(p + I)}</strong>"],
             [(I, "that is only the interest. Add the money put in."), (rnd(p + yr), f"that is after 1 year. Interest is added for {t} years.")])


def loan_repay():
    loan = random.choice([1000, 1500, 2000, 2500, 3000, 4000, 5000])
    rate = random.choice([6.5, 7.9, 8.4, 9.8, 10.9, 12.5])
    months = random.choice([6, 12, 18, 24])
    interest = rnd(loan * rate / 100 * months / 12)
    total = rnd(loan + interest)
    monthly = rnd(total / months)
    item = pick(["a second-hand car", "a kitchen", "a motorbike", "a caravan"])
    return Q(f"{name()} borrows {money(loan)} for {item}. The annual interest rate is {fnum(rate)}% and the loan is paid back over {months} months. Work out the monthly repayment.", monthly,
             [(f"Interest for 1 year: {fnum(rate)}% of {loan}", rnd(loan * rate / 100)), (f"Interest for {months} months", interest), ("Total to pay back", total), (f"Divide by {months}", monthly)],
             [f"Interest for 1 year = {fnum(rate)}% of {money(loan)} = {money2(loan * rate / 100)}",
              f"Interest for {months} months = {money2(loan * rate / 100)} × {months}/12 = {money2(interest)}", f"Total = {money(loan)} + {money2(interest)} = {money2(total)}",
              f"Monthly = {money2(total)} ÷ {months} = <strong>{money2(monthly)}</strong>"],
             [(rnd(loan / months), "you forgot the interest."), (rnd(loan * rate / 100 * months / 12 / months), "that is only the interest part. Add the loan first."),
              (total, "that is the total. Divide it by the number of months.")])


def loan_compare():
    loan = random.choice([1500, 2000, 2500, 3000])
    o1 = (random.choice([9.9, 10.9, 12.5, 7.5]), 12)
    o2 = (random.choice([8.8, 9.8, 11.5, 13.5]), 6)
    t1 = rnd(loan * (1 + o1[0] / 100 * o1[1] / 12))
    t2 = rnd(loan * (1 + o2[0] / 100 * o2[1] / 12))
    m1, m2 = rnd(t1 / o1[1]), rnd(t2 / o2[1])
    best = "Option 1" if t1 < t2 else "Option 2"
    return Multi(f"A {money(loan)} loan can be paid back in two ways. {b('Option 1:')} {fnum(o1[0])}% a year for {o1[1]} months. {b('Option 2:')} {fnum(o2[0])}% a year for {o2[1]} months.", [
        ("(a)", Q("Work out the monthly repayment for Option 1.", m1, [], [f"Interest = {money(loan)} × {fnum(o1[0])}% × 12/12 = {money2(loan * o1[0] / 100)}", f"Total = {money2(t1)}", f"{money2(t1)} ÷ 12 = {money2(m1)}"], [])),
        ("(b)", Q("Work out the monthly repayment for Option 2.", m2, [], [f"Interest = {money(loan)} × {fnum(o2[0])}% × 6/12 = {money2(loan * o2[0] / 100 / 2)}", f"Total = {money2(t2)}", f"{money2(t2)} ÷ 6 = {money2(m2)}"], [])),
        ("(c)", Q("Which option costs less in total?", best, [], [f"Option 1 total = {money2(t1)}", f"Option 2 total = {money2(t2)}", f"<strong>{best}</strong> costs less."], opts=["Option 1", "Option 2"]))])


# =============================================================== Appreciation and depreciation

def value_one_year():
    dep = random.random() < 0.55
    p = random.choice([2, 3, 4, 5, 8, 10, 12, 15, 20, 25])
    thing, v = pick([("car", 12000), ("car", 8500), ("van", 15000), ("house", 160000), ("flat", 95000), ("motorbike", 4800), ("laptop", 900), ("caravan", 14000)]) if dep else pick([("house", 150000), ("flat", 92000), ("painting", 2400), ("antique clock", 800), ("house", 210000)])
    ch = rnd(v * p / 100)
    new = v - ch if dep else v + ch
    if not dep and thing in ("car", "van", "motorbike", "laptop", "caravan"):
        raise Skip
    return Q(f"{'An' if thing[0] in 'aeiou' else 'A'} {thing} is worth {money(v)}. Each year its value {'falls' if dep else 'rises'} by {p}%. How much is it worth after 1 year?", new,
             [(f"{p}% of {money(v)}", ch), ("Take it off" if dep else "Add it on", new)],
             [f"{p}% of {money(v)} = {money2(ch)}", f"{money(v)} {'−' if dep else '+'} {money2(ch)} = <strong>{money2(new)}</strong>"],
             [(ch, "that is the change in value. " + ("Take it off the starting value." if dep else "Add it to the starting value.")), (v + ch if dep else v - ch, "check: does the value go up or down?")])


def value_years():
    dep = random.random() < 0.5
    p = random.choice([5, 10, 12, 15, 20, 25])
    yrs = random.choice([2, 3])
    thing, v = pick([("car", 14000), ("car", 9000), ("motorbike", 6500), ("van", 18000)]) if dep else pick([("house", 150000), ("flat", 120000), ("house", 200000), ("flat", 85000)])
    cur = v
    steps, sol = [], []
    for y in range(1, yrs + 1):
        ch = cur * p / 100
        nxt = cur - ch if dep else cur + ch
        steps.append((f"Value after year {y}: {p}% {'off' if dep else 'on'} {money2(cur)}", rnd(nxt)))
        sol.append(f"Year {y}: {p}% of {money2(cur)} = {money2(ch)}, so {money2(cur)} {'−' if dep else '+'} {money2(ch)} = {money2(nxt)}")
        cur = rnd(nxt)
    first = rnd(v * (1 - p / 100) if dep else v * (1 + p / 100))
    return Q(f"A {thing} is worth {money(v)}. Each year its value {'falls' if dep else 'rises'} by {p}% of its value at the start of that year. How much is it worth after {yrs} years? (to the nearest penny)", cur,
             steps, sol + [f"Value after {yrs} years = <strong>{money2(cur)}</strong>"],
             [(rnd(v * (1 - yrs * p / 100) if dep else v * (1 + yrs * p / 100)), f"each year the {p}% is taken from the NEW value, not the starting value."), (first, f"that is after 1 year only. Repeat for {yrs} years.")])
