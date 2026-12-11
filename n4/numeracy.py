"""National 4 Numeracy skills: percentages, fractions, ratio, time, speed, currency, measures, probability, charts."""
import math
import random
from fractions import Fraction

from . import kit as K
from .kit import *

NAMES = ["Amy", "Ben", "Chloe", "Dan", "Eilidh", "Fraser", "Gemma", "Hamish", "Iona", "Jack", "Kirsty", "Liam",
         "Maya", "Neil", "Orla", "Paul", "Ruth", "Sam", "Tara", "Zac"]


def name():
    return pick(NAMES)


# =============================================================== Percentages

def pct_of_amount():
    p = pick([5, 10, 15, 20, 25, 30, 40, 50, 60, 75])
    amt = pick([40, 60, 80, 120, 150, 160, 200, 240, 300, 360, 400, 500, 800])
    if K.NC:
        p, amt = pick([10, 20, 25, 50, 75]), pick([40, 80, 120, 200, 400, 600])
    ans = amt * p / 100
    ctx = pick([("a class of {a} pupils", "pupils"), ("a crowd of {a} people", "people"), ("a bill of £{a}", "£")])
    if ctx[1] == "£":
        text = f"What is {p}% of £{amt}?"
        fmt = money
    else:
        text = f"In {ctx[0].format(a=amt)}, {p}% wear glasses. How many is that?"
        fmt = lambda x: fnum(x)
    return Q(text, ans, [(f"Write {p}% as a decimal (divide by 100)", p / 100), (f"Multiply {fnum(p / 100)} by {amt}", ans)],
             [f"{p}% = {p} ÷ 100 = {fnum(p / 100)}", f"{fnum(p / 100)} × {amt} = {fmt(ans)}"],
             [(amt * p, "you forgot to divide by 100."), (amt / p if p else 0, "you divided by the percentage. Multiply by it as a decimal.")])


def vat():
    price = pick([120, 150, 200, 250, 300, 340, 400, 450, 500, 600, 700, 800, 1200])
    if K.NC:
        price = pick([100, 200, 250, 300, 400, 500, 600, 800])
    item = pick(["TV", "laptop", "washing machine", "sofa", "bike", "games console", "phone"])
    v = price * 0.2
    return Q(f"A {item} costs {money(price)} + VAT. VAT is 20%. What is the total price?", price + v,
             [(f"Work out the VAT: 20% of {money(price)}", v), ("Add the VAT to the price", price + v)],
             [f"20% of {money(price)} = {money(price)} ÷ 5 = {money(v)}", f"Total = {money(price)} + {money(v)} = {money(price + v)}"],
             [(v, "that is only the VAT. Add it to the price."), (price - v, "you took the VAT off. VAT is added on.")])


def discount():
    p = pick([10, 15, 20, 25, 30, 40, 50])
    price = pick([40, 60, 80, 120, 140, 160, 200, 240, 300])
    if K.NC:
        p, price = pick([10, 20, 25, 50]), pick([40, 60, 80, 120, 200])
    item = pick(["jacket", "pair of trainers", "bike helmet", "coat", "tent", "school bag"])
    d = price * p / 100
    return Q(f"A {item} costs {money(price)}. In a sale it is {p}% off. What is the sale price?", price - d,
             [(f"Work out the discount: {p}% of {money(price)}", d), ("Take the discount off the price", price - d)],
             [f"{p}% of {money(price)} = {money(d)}", f"Sale price = {money(price)} − {money(d)} = {money(price - d)}"],
             [(d, "that is the discount. Take it off the price."), (price + d, "you added it. A sale takes money off.")])


def pct_increase():
    p = pick([2, 3, 4, 5, 6, 8, 10, 12])
    what, base = pick([("rent", 450), ("rent", 520), ("bus fare", 60), ("season ticket", 340), ("membership", 240), ("monthly bill", 85)])
    inc = base * p / 100
    return Q(f"The {what} is {money(base)}. It goes up by {p}%. What is the new amount?", base + inc,
             [(f"Work out the increase: {p}% of {money(base)}", inc), ("Add it on", base + inc)],
             [f"{p}% of {money(base)} = {money(inc)}", f"New amount = {money(base)} + {money(inc)} = {money(base + inc)}"],
             [(inc, "that is only the increase. Add it to the old amount."), (base - inc, "it goes UP, so add.")])


def pct_of_total():
    total = pick([20, 25, 40, 50, 80, 20, 25, 50, 200, 250])
    part = random.choice([k for k in range(1, total) if (k * 100 / total) == int(k * 100 / total) and 5 <= k * 100 / total <= 95])
    ans = part * 100 / total
    t = pick([("A pupil scores {p} out of {t} in a test. What is the score as a percentage?", ""),
              ("{p} out of {t} pupils in a class walk to school. What percentage walk?", "")])[0]
    return Q(t.format(p=part, t=total) , ans,
             [(f"Write the score as a fraction: {part}/{total}. Divide {part} ÷ {total}", part / total), ("Multiply by 100", ans)],
             [f"{part} ÷ {total} = {fnum(part / total, 4)}", f"{fnum(part / total, 4)} × 100 = {fnum(ans)}%"],
             [(part / total, "that is a decimal. Multiply by 100 to get a percentage."), (total / part, "you divided the wrong way round. Part ÷ whole.")])


# =============================================================== Fractions

def frac_of_amount():
    d = pick([3, 4, 5, 6, 8, 10])
    n = random.randint(1, d - 1)
    unit = random.randint(2, 12) * (5 if d in (4, 8, 10) else 1)
    amt = d * unit
    ans = n * unit
    ctx = pick(["A bag has {a} sweets. A pupil eats {f} of them. How many do they eat?",
                "A class has {a} pupils. {f} of them have a pet. How many pupils have a pet?",
                "A shop has {a} bikes. {f} of them are sold. How many are sold?"])
    return Q(ctx.format(a=amt, f=f"{n}/{d}"), ans,
             [(f"Find 1/{d}: divide {amt} by {d}", unit), (f"Find {n}/{d}: multiply by {n}", ans)],
             [f"1/{d} of {amt} = {amt} ÷ {d} = {unit}", f"{n}/{d} of {amt} = {n} × {unit} = {ans}"],
             [(unit, f"that is only 1/{d}. Multiply by the top number ({n})."), (amt * n, "divide by the bottom number first.")])


def frac_simplify():
    d = pick([2, 3, 4, 5, 6, 7, 8, 9])
    n = random.choice([k for k in range(1, d) if math.gcd(k, d) == 1])
    k = pick([2, 3, 4, 5, 6])
    big_n, big_d = n * k, d * k
    f = Fraction(big_n, big_d)
    return Q(f"Write {big_n}/{big_d} in its simplest form.", f"{n}/{d}",
             [(f"What number goes into both {big_n} and {big_d}?", k)],
             [f"Divide the top and bottom by {k}.", f"{big_n} ÷ {k} = {n} and {big_d} ÷ {k} = {d}", f"{big_n}/{big_d} = {n}/{d}"],
             [])


def frac_convert():
    kind = random.choice(["fp", "pd", "ff"])
    if kind == "fp":
        d = pick([2, 4, 5, 8, 10, 20, 25])
        n = random.randint(1, d - 1)
        dec = n / d
        return Q(f"Write {n}/{d} as a percentage.", dec * 100,
                 [(f"Divide {n} by {d}", dec), ("Multiply by 100", dec * 100)],
                 [f"{n} ÷ {d} = {fnum(dec, 4)}", f"{fnum(dec, 4)} × 100 = {fnum(dec * 100)}%"],
                 [(dec, "that is the decimal. Multiply by 100 for a percentage.")])
    if kind == "pd":
        pc = pick([5, 12, 20, 35, 45, 60, 75, 80, 90, 8, 15])
        return Q(f"Write {pc}% as a decimal.", pc / 100, [], [f"Divide by 100: {pc} ÷ 100 = {fnum(pc / 100, 3)}"],
                 [(pc / 10, "divide by 100, not 10.")])
    pc = pick([10, 20, 25, 40, 50, 60, 75, 80])
    f = Fraction(pc, 100)
    return Q(f"Write {pc}% as a fraction in its simplest form.", f"{f.numerator}/{f.denominator}",
             [], [f"{pc}% = {pc}/100", f"Divide top and bottom by {math.gcd(pc, 100)}: {f.numerator}/{f.denominator}"], [])


def frac_compare():
    d = pick([4, 5, 8, 10, 20])
    items = []
    n = random.randint(1, d - 1)
    pct = random.randint(5, 95)
    dec = round(random.randint(5, 95) / 100, 2)
    vals = {f"{n}/{d}": n / d, f"{pct}%": pct / 100, f"{dec}".rstrip("0"): dec}
    if len({round(v, 4) for v in vals.values()}) < 3:
        raise Skip
    order = sorted(vals, key=vals.get)
    ans = ", ".join(order)
    opts = []
    keys = list(vals)
    while len(opts) < 4:
        s = ", ".join(random.sample(keys, 3))
        if s not in opts:
            opts.append(s)
    if ans not in opts:
        opts[0] = ans
    random.shuffle(opts)
    steps = [(f"{k} as a percentage", round(v * 100, 2)) for k, v in vals.items()]
    return Q(f"Put these in order, <strong>smallest first</strong>: <strong>{'; '.join(keys)}</strong>", ans, steps,
             [f"{k} = {fnum(v * 100)}%" for k, v in vals.items()] + [f"Smallest first: <strong>{ans}</strong>"], opts=opts)


# =============================================================== Ratio and proportion

def ratio_share():
    a, bb = random.sample(range(1, 8), 2)
    if math.gcd(a, bb) != 1:
        raise Skip
    unit = pick([5, 10, 12, 15, 20, 25, 30, 40])
    if K.NC:
        unit = pick([5, 10, 20])
    total = (a + bb) * unit
    who = pick([("£", "prize money"), ("", "kg of food"), ("£", "profit"), ("", "sweets")])
    n1, n2 = random.sample(NAMES, 2)
    cur, thing = who
    amt = lambda x: f"£{fnum(x)}" if cur else f"{fnum(x)}"
    suffix = "" if cur or thing == "sweets" else " kg"
    big = max(a, bb)
    sh = unit * big
    t = f"{n1} and {n2} share {fnum(total)} {thing} in the ratio {a}:{bb}. How much does the one with the bigger share get?" \
        if not cur else f"{n1} and {n2} share {amt(total)} in the ratio {a}:{bb}. How much is the bigger share?"
    return Q(t, sh,
             [(f"Add the parts of the ratio: {a} + {bb}", a + bb), (f"Find 1 part: {fnum(total)} ÷ {a + bb}", unit), (f"Multiply by the bigger number, {big}", sh)],
             [f"{a} + {bb} = {a + bb} parts", f"1 part = {fnum(total)} ÷ {a + bb} = {fnum(unit)}", f"Bigger share = {big} × {fnum(unit)} = {amt(sh)}"],
             [(unit, "that is only 1 part. Multiply by the bigger number in the ratio."), (total / big if big else 0, "first add the parts, then divide the total by that.")])


def ratio_check():
    a, bb = random.sample(range(1, 8), 2)
    if math.gcd(a, bb) != 1:
        raise Skip
    unit = pick([8, 10, 12, 14, 16, 20, 22, 25])
    total = (a + bb) * unit
    small = min(a, bb)
    true = small * unit
    claim = true if random.random() < 0.4 else true + random.choice([-6, -4, 4, 6, 8, 10])
    ok = claim == true
    comm = pick(["two communities", "two schools", "two clubs"])
    return Q(f"{fnum(total)} kg of food is shared between {comm} in the ratio {a}:{bb}. The smaller one gets {claim} kg. Is this correct?",
             "Yes" if ok else "No",
             [(f"Add the parts: {a} + {bb}", a + bb), (f"Find 1 part: {total} ÷ {a + bb}", unit), (f"The smaller share is {small} parts: {small} × {unit}", true)],
             [f"{a} + {bb} = {a + bb}", f"1 part = {total} ÷ {a + bb} = {unit} kg", f"Smaller share = {small} × {unit} = {true} kg",
              f"The question says {claim} kg, so the answer is <strong>{'Yes' if ok else 'No'}</strong>."], opts=["Yes", "No"])


def ratio_simplify():
    a, bb = random.sample(range(1, 9), 2)
    if math.gcd(a, bb) != 1:
        raise Skip
    k = pick([2, 3, 4, 5, 6, 10])
    return Q(f"Write the ratio {a * k}:{bb * k} in its simplest form.", f"{a}:{bb}", [(f"What number goes into both {a * k} and {bb * k}?", k)],
             [f"Divide both numbers by {k}.", f"{a * k} ÷ {k} = {a}, {bb * k} ÷ {k} = {bb}", f"Simplest form: {a}:{bb}"], [])


def proportion():
    kind = pick(["recipe", "cost", "work"])
    if kind == "recipe":
        n1 = pick([2, 4, 6, 8])
        n2 = random.choice([x for x in range(1, 13) if x != n1])
        item, per, unit = pick([("flour", 50, "g"), ("sugar", 25, "g"), ("milk", 100, "ml"), ("butter", 40, "g")])
        a1 = per * n1
        ans = per * n2
        return Q(f"A recipe for {n1} people needs {a1} {unit} of {item}. How much {item} is needed for {n2} people?", ans,
                 [(f"Find the amount for 1 person: {a1} ÷ {n1}", per), (f"Multiply by {n2}", ans)],
                 [f"1 person: {a1} ÷ {n1} = {per} {unit}", f"{n2} people: {per} × {n2} = {ans} {unit}"],
                 [(per, "that is the amount for 1 person. Multiply by the number of people you want.")])
    if kind == "cost":
        n1 = random.randint(3, 8)
        price = random.choice([x for x in range(6, 60)])
        n2 = random.choice([x for x in range(2, 15) if x != n1])
        return Q(f"{n1} tickets cost {money(price * n1)}. How much do {n2} tickets cost?", price * n2,
                 [(f"Find the cost of 1 ticket: {price * n1} ÷ {n1}", price), (f"Multiply by {n2}", price * n2)],
                 [f"1 ticket: {money(price * n1)} ÷ {n1} = {money(price)}", f"{n2} tickets: {money(price)} × {n2} = {money(price * n2)}"],
                 [(price, "that is the cost of 1 ticket."), ])
    p1 = random.randint(2, 6)
    h1 = random.choice([6, 8, 9, 12])
    p2 = random.choice([x for x in range(2, 13) if x != p1 and (p1 * h1) % x == 0])
    ans = p1 * h1 / p2
    return Q(f"{p1} workers take {h1} hours to paint a hall. How many hours will {p2} workers take, working at the same rate?", ans,
             [(f"Total work in worker-hours: {p1} × {h1}", p1 * h1), (f"Divide by {p2} workers", ans)],
             [f"{p1} × {h1} = {p1 * h1} worker-hours", f"{p1 * h1} ÷ {p2} = {fnum(ans)} hours", "More workers means less time."],
             [(p2 * h1 / p1, "more workers take LESS time, so divide, don't multiply.")])


# =============================================================== Time

def clock_convert():
    h, m = random.randint(1, 11), pick([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    pm = random.random() < 0.6
    h24 = (h % 12) + (12 if pm else 0)
    if not pm and h == 12:
        h24 = 0
    if random.random() < 0.5:
        s12 = f"{h}:{m:02d} {'pm' if pm else 'am'}"
        return Q(f"Write {s12} in 24-hour time.", clock(h24 * 60 + m),
                 [], [f"{'pm' if pm else 'am'} " + ("so add 12 hours: " + f"{h} + 12 = {h + 12}" if pm else "so the hour stays the same."), f"Answer: <strong>{clock(h24 * 60 + m)}</strong>"], [])
    t24 = clock(h24 * 60 + m)
    right = f"{(h24 % 12) or 12}:{m:02d} {'pm' if h24 >= 12 else 'am'}"
    wrong1 = f"{(h24 % 12) or 12}:{m:02d} {'am' if h24 >= 12 else 'pm'}"
    wrong2 = f"{((h24 + 1) % 12) or 12}:{m:02d} {'pm' if h24 >= 12 else 'am'}"
    wrong3 = f"{((h24 + 11) % 12) or 12}:{m:02d} {'pm' if h24 >= 12 else 'am'}"
    opts = [right, wrong1, wrong2, wrong3]
    random.shuffle(opts)
    return Q(f"Which of these is {t24} in 12-hour time?", right, [], [f"{t24}: the hour is {'12 or more, so take away 12' if h24 >= 12 else 'under 12, so it is am'}.", f"Answer: <strong>{right}</strong>"], opts=opts)


def time_taken():
    start = random.randint(5 * 60, 22 * 60 + 30)
    start -= start % 5
    dur = random.choice([x for x in range(40, 560, 5)])
    end = start + dur
    ctx = pick(["A bus leaves at {s} and arrives at {e}.", "A train leaves Glasgow at {s} and arrives at {e}.", "A ferry sails at {s} and arrives at {e}."])
    nxt = (start // 60 + 1) * 60
    m1 = nxt - start
    last = (end // 60) * 60
    if last < nxt:
        raise Skip
    whole = (last - nxt) // 60
    m2 = end - last
    return Q(ctx.format(s=clock(start), e=clock(end)) + " How long is the journey?", hm(dur),
             [(f"Minutes from {clock(start)} to {clock(nxt)}", m1), (f"Whole hours from {clock(nxt)} to {clock(last)}", whole), (f"Minutes from {clock(last)} to {clock(end)}", m2)],
             [f"{clock(start)} to {clock(nxt)} = {m1} minutes", f"{clock(nxt)} to {clock(last)} = {whole} hours", f"{clock(last)} to {clock(end)} = {m2} minutes",
              f"Total = {whole} hours + {m1 + m2} minutes = <strong>{hm(dur)}</strong>"],
             [], dur=True)


def time_find():
    start = random.randint(6 * 60, 20 * 60)
    start -= start % 5
    dur = random.choice(range(35, 380, 5))
    end = start + dur
    forward = random.random() < 0.5
    who = name()
    if forward:
        return Q(f"{who}'s train leaves at {clock(start)}. The journey takes {hm(dur)}. At what time does it arrive? (24-hour time)", clock(end),
                 [], [f"{clock(start)} + {hm(dur)}", f"Add the hours: {clock(start + 60 * (dur // 60))}", f"Then add the minutes: <strong>{clock(end)}</strong>"], [])
    return Q(f"{who} must arrive by {clock(end)}. The journey takes {hm(dur)}. What is the latest time to leave? (24-hour time)", clock(start),
             [], [f"{clock(end)} − {hm(dur)}", f"Take away the hours: {clock(end - 60 * (dur // 60))}", f"Then take away the minutes: <strong>{clock(start)}</strong>"], [])


def timetable():
    stops = ["Harbour", "Library", "School", "Park", "Hospital", "Station"]
    cols = random.sample(stops, 4)
    first = random.randint(6 * 60, 9 * 60)
    first -= first % 5
    rows = []
    gaps = [random.choice([8, 10, 12, 15]) for _ in range(3)]
    buses = []
    t = first
    for _ in range(4):
        times = [t]
        for g in gaps:
            times.append(times[-1] + g + random.choice([0, 0, 2]))
        buses.append(times)
        t += random.choice([20, 30, 40])
    grid = table([["Stop"] + [f"Bus {i + 1}" for i in range(4)]] + [[cols[k]] + [clock(buses[i][k]) for i in range(4)] for k in range(4)])
    i = random.randint(0, 3)
    a, bb = sorted(random.sample(range(4), 2))
    dur = buses[i][bb] - buses[i][a]
    return Q(grid + f"<p>How long does Bus {i + 1} take to go from {cols[a]} to {cols[bb]}?</p>", hm(dur),
             [(f"Time Bus {i + 1} leaves {cols[a]}", clock(buses[i][a])), (f"Time Bus {i + 1} reaches {cols[bb]}", clock(buses[i][bb]))],
             [f"Leaves {cols[a]} at {clock(buses[i][a])}.", f"Reaches {cols[bb]} at {clock(buses[i][bb])}.", f"{clock(buses[i][bb])} − {clock(buses[i][a])} = <strong>{hm(dur)}</strong>"], dur=True)


# =============================================================== Speed, distance, time

def sdt_distance():
    s = pick([20, 24, 30, 36, 40, 45, 48, 50, 60, 12, 16])
    mins = pick([15, 20, 30, 45, 40, 12, 24, 36, 6, 10])
    if K.NC:
        s, mins = pick([12, 24, 36, 48, 60, 40]), pick([15, 30, 45, 10])
        if s * mins % 60:
            raise Skip
    d = s * mins / 60
    ctx = pick([("A bus", "mph", "miles"), ("A cyclist", "km/h", "km"), ("A car", "mph", "miles")])
    return Q(f"{ctx[0]} travels at a steady {s} {ctx[1]} for {mins} minutes. How far does it travel?", d,
             [(f"Change {mins} minutes to hours: {mins} ÷ 60", mins / 60), (f"Distance = speed × time: {s} × {fnum(mins / 60, 4)}", d)],
             [f"{mins} minutes = {mins} ÷ 60 = {fnum(mins / 60, 4)} hours", f"Distance = speed × time = {s} × {fnum(mins / 60, 4)} = <strong>{fnum(d)} {ctx[2]}</strong>"],
             [(s * mins, "you multiplied by the minutes. Change the minutes to hours first (÷ 60)."), (s / mins * 60 if mins else 0, "distance = speed × time")])


def sdt_speed():
    t = pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 0.25, 0.75])
    s = pick([12, 16, 20, 24, 32, 40, 48, 60, 64, 72])
    d = s * t
    return Q(f"A van travels {fnum(d)} miles in {fnum(t)} hours. What is its average speed in miles per hour?", s,
             [(f"Speed = distance ÷ time: {fnum(d)} ÷ {fnum(t)}", s)],
             [f"Speed = distance ÷ time", f"Speed = {fnum(d)} ÷ {fnum(t)} = <strong>{s} mph</strong>"],
             [(d * t, "speed = distance ÷ time, not distance × time."), (t / d, "you divided the wrong way round.")])


def sdt_time():
    s = pick([30, 40, 45, 48, 50, 60, 64, 70])
    mins = pick(range(25, 400, 5))
    d = s * mins / 60
    if abs(d - round(d, 1)) > 1e-9:
        raise Skip
    h, m = divmod(mins, 60)
    if not m or not h:
        raise Skip
    return Q(f"A coach travels {fnum(d)} miles at an average speed of {s} mph. How long does the journey take? Give your answer in hours and minutes.", hm(mins),
             [(f"Time in hours = distance ÷ speed: {fnum(d)} ÷ {s}", mins / 60), ("Whole hours", h), (f"Minutes: decimal part × 60", m)],
             [f"Time = distance ÷ speed = {fnum(d)} ÷ {s} = {fnum(mins / 60, 4)} hours", f"{fnum(mins / 60 - h, 4)} × 60 = {m} minutes", f"Time = <strong>{hm(mins)}</strong>"],
             [(f"{h} hours {int(round((mins / 60 - h) * 100))} minutes", "the decimal part of an hour is not minutes. Multiply it by 60.")] if m else [], dur=True)


# =============================================================== Currency

RATES = [("euros", "€", 1.14, 1.22), ("US dollars", "$", 1.2, 1.35), ("Australian dollars", "A$", 1.8, 2.0), ("Canadian dollars", "C$", 1.65, 1.8),
         ("Swiss francs", "CHF ", 1.05, 1.2), ("Turkish lira", "", 38, 44), ("Indian rupees", "", 100, 110), ("Japanese yen", "", 175, 195)]


def rate_for(r):
    return round(random.uniform(r[2], r[3]), 2 if r[2] < 10 else 1 if r[2] < 100 else 0)


def fx_to_foreign():
    r = pick(RATES)
    rate = rate_for(r)
    gbp = pick([100, 150, 200, 250, 300, 350, 400, 500, 600, 750, 800])
    ans = rnd(gbp * rate)
    return Q(f"The exchange rate is £1 = {fnum(rate)} {r[0]}. How many {r[0]} will you get for £{gbp}?", ans,
             [(f"Multiply £{gbp} by {fnum(rate)}", ans)],
             [f"Pounds to {r[0]}: multiply.", f"£{gbp} × {fnum(rate)} = <strong>{fnum(ans)} {r[0]}</strong>"],
             [(rnd(gbp / rate), "you divided. Going FROM pounds, multiply by the rate.")])


def fx_to_pounds():
    r = pick(RATES)
    rate = rate_for(r)
    gbp = pick([20, 25, 30, 40, 50, 60, 75, 80, 90, 120, 150])
    foreign = rnd(gbp * rate)
    ans = rnd(foreign / rate)
    item = pick(["a jacket", "a meal for two", "a pair of sunglasses", "a taxi ride", "a theme park ticket", "a souvenir"])
    return Q(f"On holiday, {item} costs {fnum(foreign)} {r[0]}. The exchange rate is £1 = {fnum(rate)} {r[0]}. How much is that in pounds? (to the nearest penny)", ans,
             [(f"Divide {fnum(foreign)} by {fnum(rate)}", ans)],
             [f"{r[0].capitalize()} to pounds: divide.", f"{fnum(foreign)} ÷ {fnum(rate)} = <strong>{money2(ans)}</strong>"],
             [(rnd(foreign * rate), "you multiplied. Going BACK to pounds, divide by the rate.")])


def fx_holiday():
    r = pick(RATES[:5])
    rate = rate_for(r)
    gbp = pick([200, 300, 400, 500, 800])
    got = rnd(gbp * rate)
    spend = rnd(got * pick([0.5, 0.6, 0.75]))
    left = rnd(got - spend)
    return Multi(f"{name()} changes £{gbp} into {r[0]} before a trip. The exchange rate is £1 = {fnum(rate)} {r[0]}.", [
        ("(a)", Q("How many " + r[0] + " do they get?", got, [], [f"£{gbp} × {fnum(rate)} = {fnum(got)} {r[0]}"], [(rnd(gbp / rate), "multiply by the rate when going from pounds.")])),
        ("(b)", Q(f"They spend {fnum(spend)} {r[0]}. How many {r[0]} are left?", left, [], [f"{fnum(got)} − {fnum(spend)} = {fnum(left)} {r[0]}"], [])),
        ("(c)", Q(f"They change the rest back into pounds at the same rate. How much do they get? (to the nearest penny)", rnd(left / rate), [],
                  [f"{fnum(left)} ÷ {fnum(rate)} = {money2(rnd(left / rate))}"], [(rnd(left * rate), "going back to pounds, divide.")]))])


# =============================================================== Measures

def read_ruler():
    lo = pick([0, 0, 10, 20, 100])
    span = pick([10, 20, 50, 100, 5])
    minor = {10: 1, 20: 2, 50: 5, 100: 10, 5: 0.5}[span]
    major = {10: 5, 20: 10, 50: 10, 100: 50, 5: 1}[span]
    hi = lo + span
    k = random.randint(1, int(round(span / minor)) - 1)
    val = lo + k * minor
    unit = pick(["cm", "kg", "°C", "litres", "mph"])
    return Q(f"{b('Read the scale.')} What value does the arrow point to?" + ruler_svg(lo, hi, major, minor, val, unit), val,
             [(f"What is the gap between the long marks?", major), (f"How many small steps between long marks? What is each small step worth?", minor)],
             [f"The long marks go up in {fnum(major)}s.", f"Each small mark is {fnum(minor)}.", f"The arrow points to <strong>{fnum(val)} {unit}</strong>."], tol=minor * 0.45)


def jar_question():
    total = pick([1, 2, 2, 3, 5])
    step = {1: 0.25, 2: 0.25, 3: 0.5, 5: 0.5}[total]
    k = random.randint(1, int(total / step) - 1)
    level = k * step
    return Q(f"Some water has been poured into this measuring jar. The jar holds {total} litre{'s' if total > 1 else ''} when full. How many litres more are needed to fill it?"
             + jar_svg(total, level, step), total - level,
             [("Read the water level (litres)", level)],
             [f"The water is at {fnum(level)} litre{'' if level == 1 else 's'}.", f"{total} − {fnum(level)} = <strong>{fnum(total - level)} litre{'' if total - level == 1 else 's'}</strong>"], tol=0.01)


def metric():
    kind = pick(["kg", "m", "km", "l", "cm"])
    if kind == "kg":
        v = round(random.choice([0.5, 1.2, 2.4, 3.6, 4.25, 0.75, 6.5]), 2)
        if random.random() < .5:
            return Q(f"Change {fnum(v)} kg to grams.", v * 1000, [], ["1 kg = 1000 g", f"{fnum(v)} × 1000 = {fnum(v * 1000)} g"], [(v * 100, "1 kg is 1000 g, not 100 g.")])
        g = int(v * 1000)
        return Q(f"Change {g} g to kilograms.", v, [], ["1000 g = 1 kg", f"{g} ÷ 1000 = {fnum(v)} kg"], [(g * 1000, "to go from grams to kilograms, divide.")])
    if kind == "m":
        v = random.choice([1.5, 2.4, 3.75, 0.8, 5.2])
        return Q(f"Change {fnum(v)} m to centimetres.", v * 100, [], ["1 m = 100 cm", f"{fnum(v)} × 100 = {fnum(v * 100)} cm"], [(v * 1000, "1 m is 100 cm.")])
    if kind == "km":
        v = random.choice([2.5, 3.4, 0.6, 7.25, 1.8])
        return Q(f"Change {fnum(v)} km to metres.", v * 1000, [], ["1 km = 1000 m", f"{fnum(v)} × 1000 = {fnum(v * 1000)} m"], [(v * 100, "1 km is 1000 m.")])
    if kind == "l":
        v = random.choice([1.5, 2.25, 0.75, 3.2, 0.4])
        return Q(f"Change {fnum(v)} litres to millilitres.", v * 1000, [], ["1 litre = 1000 ml", f"{fnum(v)} × 1000 = {fnum(v * 1000)} ml"], [(v * 100, "1 litre is 1000 ml.")])
    v = random.choice([150, 240, 375, 80, 520])
    return Q(f"Change {v} cm to metres.", v / 100, [], ["100 cm = 1 m", f"{v} ÷ 100 = {fnum(v / 100)} m"], [(v / 10, "100 cm = 1 m, so divide by 100.")])


def weights():
    n = pick([6, 8, 10, 12, 15, 20, 24])
    one = pick([50, 75, 80, 100, 120, 125, 150, 200])
    if K.NC:
        n, one = pick([4, 5, 10]), pick([50, 100, 200])
    box = pick([100, 150, 225, 250, 300, 400])
    tot = box + n * one
    thing = pick(["bars of soap", "tins of beans", "packets of tea", "candles"])
    return Q(f"An empty box weighs {box} g. When {n} {thing} are put in it, the box weighs {tot} g. What is the weight of one?", one,
             [(f"Take off the box: {tot} − {box}", n * one), (f"Divide by {n}", one)],
             [f"{tot} − {box} = {n * one} g for all the {thing}", f"{n * one} ÷ {n} = <strong>{one} g</strong>"],
             [((tot) / n, "you forgot to take away the weight of the box first.")])


def temperature():
    start = random.randint(-8, 14)
    d = random.randint(4, 15)
    end = start - d if random.random() < 0.5 else start + d
    cooled = end < start
    if start >= 0 and end >= 0 or start <= 0 and end <= 0:
        raise Skip
    sa, ea = abs(start), abs(end)
    what = pick(["A liquid", "A freezer", "The air outside"])
    return Q(f"{what} {'cools' if cooled else 'warms'} from {str(start).replace('-', '−')}°C to {str(end).replace('-', '−')}°C. By how many degrees does the temperature {'drop' if cooled else 'rise'}?", d,
             [("Draw a number line. How far from the start to 0?", sa), ("How far from 0 to the end?", ea)],
             [f"From {str(start).replace('-', '−')}° to 0° is {sa} degrees.", f"From 0° to {str(end).replace('-', '−')}° is {ea} degrees.", f"{sa} + {ea} = <strong>{d} degrees</strong>"],
             [(abs(sa - ea), "the numbers are on opposite sides of 0, so add the two distances.")])


# =============================================================== Probability

def prob_simple():
    kind = pick(["bag", "spinner", "dice"])
    if kind == "bag":
        r_, g_, y_ = random.randint(2, 9), random.randint(2, 9), random.randint(1, 8)
        tot = r_ + g_ + y_
        colour, n = pick([("red", r_), ("green", g_), ("yellow", y_)])
        f = Fraction(n, tot)
        return Q(f"A bag has {r_} red, {g_} green and {y_} yellow counters. One is taken without looking. What is the probability it is {colour}? Give a fraction in its simplest form.",
                 f"{f.numerator}/{f.denominator}",
                 [("How many counters are there altogether?", tot), (f"How many are {colour}?", n)],
                 [f"Total counters = {r_} + {g_} + {y_} = {tot}", f"P({colour}) = {n}/{tot}" + (f" = {f.numerator}/{f.denominator}" if f.denominator != tot else "")],
                 [])
    if kind == "spinner":
        sec = pick([6, 8, 10, 12])
        k = random.randint(1, sec - 1)
        f = Fraction(k, sec)
        return Q(f"A spinner has {sec} equal sections. {k} of them are blue. What is the probability of landing on blue? Give a fraction in its simplest form.", f"{f.numerator}/{f.denominator}",
                 [], [f"P(blue) = {k}/{sec}" + (f" = {f.numerator}/{f.denominator}" if f.denominator != sec else "")], [])
    n = pick([2, 3, 4, 5])
    ev = {2: ("an even number", 3), 3: ("a number bigger than 4", 2), 4: ("a number less than 3", 2), 5: ("an odd number", 3)}[n]
    f = Fraction(ev[1], 6)
    return Q(f"A fair dice is rolled. What is the probability of getting {ev[0]}? Give a fraction in its simplest form.", f"{f.numerator}/{f.denominator}",
             [("How many numbers does the dice have?", 6), ("How many of them are " + ev[0] + "?", ev[1])],
             [f"{ev[1]} out of 6 numbers: {ev[1]}/6 = {f.numerator}/{f.denominator}"], [])


def prob_compare():
    if random.random() < 0.5:
        for _ in range(50):
            m1, m2 = random.randint(12, 45), random.randint(12, 45)
            t1, t2 = random.randint(3, 9), random.randint(3, 9)
            if abs(t1 / m1 - t2 / m2) > 0.015:
                break
        else:
            raise Skip
        ans = "Club A" if t1 / m1 > t2 / m2 else "Club B"
        return Q(f"Two clubs choose people at random to go on a trip. Club A has {m1} members and {t1} places. Club B has {m2} members and {t2} places. Which club gives any one member the better chance of going?", ans,
                 [("Club A: places ÷ members (to 3 decimal places)", rnd(t1 / m1, 3)), ("Club B: places ÷ members (to 3 decimal places)", rnd(t2 / m2, 3))],
                 [f"Club A: {t1}/{m1} = {fnum(t1 / m1, 3)}", f"Club B: {t2}/{m2} = {fnum(t2 / m2, 3)}", f"The bigger number is the better chance: <strong>{ans}</strong>"], opts=["Club A", "Club B"])
    for _ in range(80):
        gs = [(random.randint(6, 16)) for _ in range(3)]
        ws = [random.randint(3, g - 1) for g in gs]
        vals = [w / g for w, g in zip(ws, gs)]
        if min(abs(vals[i] - vals[j]) for i in range(3) for j in range(i)) > 0.02:
            break
    else:
        raise Skip
    best = "ABC"[vals.index(max(vals))]
    teams = "ABC"
    return Q("Three teams have played these games. " + " ".join(f"Team {teams[i]} won {ws[i]} out of {gs[i]}." for i in range(3)) + " Which team has the best winning record?",
             f"Team {best}",
             [(f"Team {teams[i]}: {ws[i]} ÷ {gs[i]} (3 decimal places)", rnd(vals[i], 3)) for i in range(3)],
             [f"Team {teams[i]}: {ws[i]}/{gs[i]} = {fnum(vals[i], 3)}" for i in range(3)] + [f"The biggest is <strong>Team {best}</strong>."],
             opts=[f"Team {t}" for t in teams])


# =============================================================== Charts and tables

def bar_read():
    cats = random.choice([["Walk", "Bus", "Car", "Cycle"], ["Cat", "Dog", "Fish", "Rabbit"], ["Mon", "Tue", "Wed", "Thu", "Fri"], ["Pizza", "Pasta", "Curry", "Salad"]])
    vals = [random.randint(2, 18) for _ in cats]
    if len(set(vals)) < len(vals):
        raise Skip
    title = {"Walk": "How pupils travel to school", "Cat": "Favourite pets", "Mon": "Books borrowed each day", "Pizza": "Favourite dinners"}[cats[0]]
    ytitle = "Number of pupils" if cats[0] != "Mon" else "Books"
    img = f"<p><strong>{title}</strong></p>" + bar_chart_svg(cats, vals, ytitle, "", title)
    kind = pick(["one", "diff", "total"])
    i, j = random.sample(range(len(cats)), 2)
    if kind == "one":
        return Q(img + f"<p>How many chose {cats[i]}?</p>", vals[i], [], [f"Read the top of the {cats[i]} bar: <strong>{vals[i]}</strong>"], [])
    if kind == "diff":
        return Q(img + f"<p>How many more chose {cats[i]} than {cats[j]}?</p>", abs(vals[i] - vals[j]),
                 [(f"{cats[i]}", vals[i]), (f"{cats[j]}", vals[j])],
                 [f"{cats[i]} = {vals[i]}, {cats[j]} = {vals[j]}", f"Difference = {max(vals[i], vals[j])} − {min(vals[i], vals[j])} = <strong>{abs(vals[i] - vals[j])}</strong>"],
                 [(vals[i] + vals[j], "'How many more' means subtract.")]) if vals[i] != vals[j] else None
    return Q(img + "<p>How many people are there altogether?</p>", sum(vals), [], ["Add the bars: " + " + ".join(map(str, vals)) + f" = <strong>{sum(vals)}</strong>"], [])


def pie_question():
    cats = random.choice([["UK", "France", "Italy", "Germany", "Others"], ["Football", "Rugby", "Tennis", "Swimming"], ["Bus", "Car", "Walk", "Bike"]])
    n = len(cats)
    for _ in range(100):
        angs = [random.choice(range(20, 160, 10)) for _ in range(n - 1)]
        last = 360 - sum(angs)
        if last >= 20:
            break
    else:
        raise Skip
    angs.append(last)
    k = random.randint(0, n - 1)
    ang = angs[k]
    for _ in range(200):
        total = random.choice(range(60, 800, 10))
        if total * ang % 360 == 0:
            break
    else:
        raise Skip
    ans = total * ang // 360
    return Q(f"A survey asked {total} people about their favourite. The pie chart shows the answers. How many people chose {cats[k]}?" + pie_svg(angs, cats, "Pie chart", show_angle=[k]), ans,
             [("What fraction of the circle is it? Angle ÷ 360", ang / 360), (f"Multiply by {total}", ans)],
             [f"Fraction = {ang}/360", f"{ang}/360 × {total} = <strong>{ans}</strong>"],
             [(total * ang / 100, "the whole circle is 360°, so divide by 360."), (ang, "that is the angle. Work out the fraction of the total.")])


def table_best():
    banks = ["A", "B", "C", "D"]
    rates = {}
    for _ in range(100):
        rates = {b_: [round(random.choice([1.1, 1.2, 1.3, 1.4, 1.5, 1.6]), 1) for _ in range(3)] for b_ in banks}
        band = random.randint(0, 2)
        col = [rates[b_][band] for b_ in banks]
        if col.count(max(col)) == 1:
            break
    else:
        raise Skip
    amts = [("less than £1000", 500), ("between £1000 and £5000", 3700), ("more than £5000", 6200)]
    label, example = amts[band]
    best = banks[col.index(max(col))]
    grid = table([["Bank", "Less than £1000", "Between £1000 and £5000", "More than £5000"]] + [[f"Bank {b_}"] + [f"{v}%" for v in rates[b_]] for b_ in banks])
    return Q(f"The table shows the yearly interest rate each bank pays on savings.{grid}<p>Which bank pays the most interest on {money(example)}?</p>", f"Bank {best}",
             [(f"Which column does {money(example)} fit? ({label}) Read down that column.", f"{max(col)}%")],
             [f"{money(example)} is {label}.", f"The highest rate in that column is {max(col)}%.", f"<strong>Bank {best}</strong>"], opts=[f"Bank {b_}" for b_ in banks])


def phone_plans():
    need = (random.choice([100, 110, 120, 150]), random.choice([500, 600, 700, 800]), random.choice([100, 150, 200]))
    plans = []
    ok_i = random.randint(0, 2)
    for i in range(3):
        if i == ok_i:
            plans.append((need[0] + random.choice([0, 10, 20]), need[1] + random.choice([0, 50, 100, 250]), need[2] + random.choice([0, 10, 30])))
        else:
            c = list(need)
            lacks = random.randrange(3)
            for k in range(3):
                c[k] = need[k] + random.choice([10, 20, 50]) * (1 if k == 0 else 5 if k == 1 else 1)
            c[lacks] = need[lacks] - random.choice([10, 20, 30]) * (1 if lacks == 0 else 5 if lacks == 1 else 1)
            plans.append(tuple(c))
    grid = table([["", "Company A", "Company B", "Company C"], ["Calls (minutes)"] + [p[0] for p in plans], ["Texts"] + [p[1] for p in plans], ["Internet (MB)"] + [p[2] for p in plans]])
    return Q(f"Three companies offer a phone contract at the same price.{grid}<p>{name()} needs at least {need[0]} minutes of calls, {need[1]} texts and {need[2]} MB of internet. Which company is best for them?</p>",
             f"Company {'ABC'[ok_i]}",
             [], [f"They need {need[0]} minutes, {need[1]} texts and {need[2]} MB.", "Check each company. It must have at least that much of all three.", f"Only <strong>Company {'ABC'[ok_i]}</strong> has enough of everything."],
             opts=["Company A", "Company B", "Company C"])
