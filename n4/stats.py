"""National 4 Statistics: frequency tables, averages and range, comparing data, scatter graphs."""
import math
import random
import statistics as st

from .kit import *
from .numeracy import name, bar_chart_svg


def _list(xs):
    return ", ".join(fnum(x) for x in xs)


# =============================================================== Frequency tables and graphs

def freq_table():
    cats, noun = random.choice([(["weather", "beach", "football", "sightseeing"], "reason for choosing a holiday"), (["pizza", "burger", "pasta", "curry"], "dinner"), (["red", "blue", "green", "yellow"], "colour"), (["bus", "car", "walk", "bike"], "way to travel to school")])
    n = random.randint(18, 24)
    data = [random.choice(cats[:2] * 2 + cats[2:]) for _ in range(n)]
    counts = {c: data.count(c) for c in cats}
    top = [c for c in cats if counts[c] == max(counts.values())]
    if len(top) != 1:
        raise Skip
    c = random.choice(cats)
    kind = random.choice(["one", "mode", "total"])
    listing = "<p><strong>" + ", ".join(data) + "</strong></p>"
    head = f"<p>{n} people were asked about their favourite {noun}. Here are the answers.</p>{listing}"
    if kind == "one":
        return Q(head + f"<p>Make a tally. How many people answered <strong>{c}</strong>?</p>", counts[c], [],
                 [f"Count every '{c}' in the list, ticking each as you go.", f"There are <strong>{counts[c]}</strong>."], [(counts[c] + 1, "you counted one too many. Tick each answer off as you go.")])
    if kind == "mode":
        return Q(head + "<p>Which answer was the most popular?</p>", top[0], [], ["Count each answer: " + ", ".join(f"{k} = {v}" for k, v in counts.items()), f"The most popular is <strong>{top[0]}</strong>."], opts=cats)
    return Q(head + f"<p>What fraction of the people answered {c}? Give your answer in its simplest form.</p>", f"{counts[c] // math.gcd(counts[c], n)}/{n // math.gcd(counts[c], n)}",
             [(f"How many answered {c}?", counts[c])], [f"{counts[c]} out of {n}: {counts[c]}/{n}" + (f" = {counts[c] // math.gcd(counts[c], n)}/{n // math.gcd(counts[c], n)}" if math.gcd(counts[c], n) > 1 else "")])


def read_freq_table():
    cats = random.choice([["0", "1", "2", "3", "4"], ["Mon", "Tue", "Wed", "Thu", "Fri"]])
    if cats[0] == "0":
        freq = [random.randint(1, 9) for _ in cats]
        total = sum(freq)
        grid = table([["Number of pets"] + cats, ["Frequency"] + [str(f) for f in freq]])
        kind = random.choice(["total", "most", "pets"])
        if kind == "total":
            return Q(f"Pupils were asked how many pets they have.{grid}<p>How many pupils were asked?</p>", total, [], [" + ".join(map(str, freq)) + f" = <strong>{total}</strong>"], [])
        if kind == "most":
            m = freq.index(max(freq))
            if freq.count(max(freq)) != 1:
                raise Skip
            return Q(f"Pupils were asked how many pets they have.{grid}<p>What is the mode (the most common number of pets)?</p>", int(cats[m]), [],
                     [f"The biggest frequency is {max(freq)}, for {cats[m]} pets.", f"Mode = <strong>{cats[m]}</strong>"], [(max(freq), "that is the frequency. The mode is the number of pets.")])
        allp = sum(int(c) * f for c, f in zip(cats, freq))
        return Q(f"Pupils were asked how many pets they have.{grid}<p>How many pets are there altogether?</p>", allp,
                 [(f"Multiply each number of pets by its frequency, then add", allp)],
                 ["Number of pets × frequency: " + " + ".join(f"{c}×{f}" for c, f in zip(cats, freq)), f"= <strong>{allp}</strong>"], [(total, "that is the number of pupils, not pets.")])
    freq = [random.randint(2, 15) for _ in cats]
    grid = table([["Day"] + cats, ["Cars sold"] + [str(f) for f in freq]])
    return Q(f"A garage records the cars it sells.{grid}<p>How many cars did it sell in the week?</p>", sum(freq), [], [" + ".join(map(str, freq)) + f" = <strong>{sum(freq)}</strong>"], [])


def choose_graph():
    bar = "A bar graph shows how many are in each group."
    sc = "A scatter graph shows if two things are linked."
    pie = "A pie chart shows fractions of a whole."
    pool = [("A survey asks pupils to pick their favourite sport from a list. Which graph is best to show how many chose each sport?", "Bar graph", bar),
            ("A scientist measures the height and the arm length of 12 people. Which graph is best to show if the two are linked?", "Scatter graph", sc),
            ("A teacher wants to show what fraction of a class chose each of 4 clubs. Which graph is best?", "Pie chart", pie),
            ("A shop counts how many ice creams of each flavour it sold. Which graph shows this best?", "Bar graph", bar),
            ("A club asks if the number of hours trained goes with the number of goals scored. Which graph is best?", "Scatter graph", sc),
            ("A family budget is split into rent, food, bills and fun. Which graph shows each part of the whole?", "Pie chart", pie),
            ("A cafe records how many drinks of each type are sold in a day. Which graph is best?", "Bar graph", bar),
            ("A teacher wants to see if the hours of sleep and the test mark are linked. Which graph is best?", "Scatter graph", sc),
            ("A council shows what fraction of waste is recycled, burned or buried. Which graph is best?", "Pie chart", pie),
            ("A school counts pupils in each year group. Which graph is best?", "Bar graph", bar),
            ("A garage compares the age of cars and their value to see if they are linked. Which graph is best?", "Scatter graph", sc),
            ("A pupil wants to show what fraction of the school day is lessons, breaks and lunch. Which graph is best?", "Pie chart", pie)]
    t, a, why = random.choice(pool)
    return Q(t, a, [], [why, f"Answer: <strong>{a}</strong>"], opts=["Bar graph", "Scatter graph", "Pie chart"])


def make_bar_graph():
    cats = random.choice([["Weather", "Beach", "Football", "Sightseeing"], ["Pizza", "Burger", "Pasta", "Curry"], ["Cat", "Dog", "Fish", "Rabbit"]])
    vals = [random.randint(3, 12) for _ in cats]
    if len(set(vals)) < 4:
        raise Skip
    i = vals.index(max(vals))
    return Q(f"The bar graph shows the results of a survey.{bar_chart_svg(cats, vals, 'Frequency', '', 'Survey results')}<p>Which choice would you pick as the main theme of an advert, and why? Choose the most popular.</p>",
             cats[i], [], [f"The tallest bar is {cats[i]} with {vals[i]} votes.", f"Answer: <strong>{cats[i]}</strong>, because most people chose it."], opts=cats)


# =============================================================== Averages and range

def averages():
    n = random.randint(5, 9)
    data = [random.randint(2, 30) for _ in range(n)]
    kind = random.choice(["mean", "median", "mode", "range"])
    unit = pick([("goals scored", ""), ("minutes late", ""), ("points", "")])[0]
    ctx = f"{name()} recorded these {unit} in {n} matches: <strong>{_list(data)}</strong>."
    if kind == "mean":
        if sum(data) % n:
            data[-1] += n - sum(data) % n
            ctx = f"{name()} recorded these {unit} in {n} matches: <strong>{_list(data)}</strong>."
        m = sum(data) // n
        return Q(ctx + " Work out the mean.", m, [("Add up all the numbers", sum(data)), (f"Divide by how many there are ({n})", m)],
                 [" + ".join(map(str, data)) + f" = {sum(data)}", f"Mean = {sum(data)} ÷ {n} = <strong>{m}</strong>"], [(sum(data), "that is the total. Divide by how many numbers there are.")])
    if kind == "median":
        s = sorted(data)
        med = st.median(s)
        return Q(ctx + " Work out the median.", med, [("Put the numbers in order, smallest first. What is the middle?", med)],
                 ["In order: " + _list(s), f"The middle {'number' if n % 2 else 'two numbers are ' + fnum(s[n // 2 - 1]) + ' and ' + fnum(s[n // 2]) + ', so the median is halfway between them:'} <strong>{fnum(med)}</strong>"],
                 [(data[n // 2], "you must put the numbers in order first.")])
    if kind == "mode":
        m = st.multimode(data)
        if len(m) != 1 or data.count(m[0]) < 2:
            data = data[:-2] + [data[0], data[0]]
            m = st.multimode(data)
            if len(m) != 1:
                raise Skip
        ctx = f"{name()} recorded these {unit} in {n} matches: <strong>{_list(data)}</strong>."
        return Q(ctx + " Write down the mode.", m[0], [], [f"The mode is the number that appears most often: <strong>{m[0]}</strong>"], [])
    r = max(data) - min(data)
    return Q(ctx + " Work out the range.", r, [("Biggest number", max(data)), ("Smallest number", min(data))],
             [f"Range = biggest − smallest = {max(data)} − {min(data)} = <strong>{r}</strong>"], [(max(data) + min(data), "range means subtract, not add.")])


def mean_range():
    n = random.randint(5, 7)
    base = random.randint(12, 28)
    data = [base + random.randint(-6, 8) for _ in range(n)]
    if sum(data) % n:
        data[-1] += n - sum(data) % n
    mean = sum(data) // n
    rg = max(data) - min(data)
    place = pick(["Spain", "Glasgow", "Oban", "Cairo"])
    return Multi(f"The highest temperature (°C) each day for {n} days in {place} was <strong>{_list(data)}</strong>.", [
        ("(a)", Q("Work out the mean temperature.", mean, [("Total of the temperatures", sum(data))], [" + ".join(map(str, data)) + f" = {sum(data)}", f"{sum(data)} ÷ {n} = {mean}"], [(sum(data), "divide the total by the number of days.")])),
        ("(b)", Q("Work out the range.", rg, [], [f"{max(data)} − {min(data)} = {rg}"], [(max(data) + min(data), "range = biggest − smallest.")]))])


def compare_sets():
    n = random.randint(5, 7)

    def make(base, spread):
        d = [base + random.randint(-spread, spread) for _ in range(n)]
        if sum(d) % n:
            d[-1] += n - sum(d) % n
        return d

    for _ in range(80):
        a = make(random.randint(24, 30), 2)
        bb = make(random.randint(14, 24), 6)
        if abs(sum(a) // n - sum(bb) // n) >= 3 and abs((max(a) - min(a)) - (max(bb) - min(bb))) >= 2 and min(bb) >= 5:
            break
    else:
        raise Skip
    pa, pb = random.sample(["Spain", "Egypt", "Greece", "Italy"], 1)[0], random.choice(["Glasgow", "Dundee", "Inverness", "Aberdeen"])
    ma, mb = sum(a) // n, sum(bb) // n
    ra, rb = max(a) - min(a), max(bb) - min(bb)
    ctx = f"The highest temperature (°C) on {n} days:<br>{b(pa + ':')} {_list(a)}<br>{b(pb + ':')} {_list(bb)}"
    cons = pa if ra < rb else pb
    hot = pa if ma > mb else pb
    return Multi(ctx, [
        ("(a)", Q(f"Work out the mean temperature in {pa}.", ma, [], [f"{sum(a)} ÷ {n} = {ma}"], [])),
        ("(b)", Q(f"Work out the range in {pa}.", ra, [], [f"{max(a)} − {min(a)} = {ra}"], [])),
        ("(c)", Q(f"Work out the mean temperature in {pb}.", mb, [], [f"{sum(bb)} ÷ {n} = {mb}"], [])),
        ("(d)", Q(f"Work out the range in {pb}.", rb, [], [f"{max(bb)} − {min(bb)} = {rb}"], [])),
        ("(e)", Q("Which place had the higher mean temperature?", hot, [], [f"{pa}: mean {ma}. {pb}: mean {mb}.", f"Higher mean: <strong>{hot}</strong>"], opts=[pa, pb])),
        ("(f)", Q("Which place had more consistent temperatures (less spread out)?", cons, [], [f"{pa}: range {ra}. {pb}: range {rb}.", "A smaller range means the numbers are closer together.", f"More consistent: <strong>{cons}</strong>"], opts=[pa, pb]))])


# =============================================================== Scatter graphs

def scatter_read():
    for _ in range(50):
        pairs = random.choice([("Hours of revision", "Test score (%)", 10, 100, 10, "hours", "score"),
                               ("Temperature (°C)", "Ice creams sold", 30, 200, 20, "temperature", "ice creams"),
                               ("Distance (miles)", "Time taken (hours)", 280, 7, 40, "distance", "time")])
        xt, yt, xm, ym, xs, xw, yw = pairs
        if xm == 280:
            xs_, ys_ = 40, 1
        elif xm == 30:
            xs_, ys_ = 5, 20
        else:
            xs_, ys_ = 1, 10
        slope = ym / xm * 0.85
        icpt = ym * 0.06
        pts = []
        for i in range(8):
            x = random.uniform(xm * 0.1, xm * 0.9)
            y = icpt + slope * x + random.uniform(-ym * 0.07, ym * 0.07)
            if 0 < y < ym * 0.98:
                pts.append((round(x, 1), round(y, 1)))
        if len(pts) >= 7:
            break
    else:
        raise Skip
    x1, x2 = 0, xm
    best = ((x1, icpt), (x2, icpt + slope * x2))
    if xm == 280:
        xr = pick([100, 120, 140, 160, 180, 200])
    elif xm == 30:
        xr = pick([10, 15, 20, 25])
    else:
        xr = pick([2, 4, 5, 6, 7, 8])
    ans = icpt + slope * xr
    gap = ym / 20
    img = scatter_svg(pts, xm, ym, xs_, int(max(1, ys_)), xt, yt, best, "Scatter graph with line of best fit", guide=xr)
    xs_ = xs_
    return Q(f"The scatter graph shows {xw} and {yw} with a line of best fit.{img}<p>Use the line of best fit to estimate the {yw} when the {xw} is {fnum(xr)}.</p>", rnd(ans, 1),
             [],
             [f"Find {fnum(xr)} on the bottom axis.", "Go straight up to the line of best fit (the dashed line helps).", f"Go across to the side axis: about <strong>{fnum(rnd(ans, 1))}</strong>."], tol=max(gap, ym / 25))


def correlation_type():
    kind = random.choice(["positive", "negative", "none"])
    xs = [random.randint(2, 28) for _ in range(9)]
    if kind == "positive":
        pts = [(x, min(95, max(5, 5 + x * 3 + random.randint(-8, 8)))) for x in xs]
    elif kind == "negative":
        pts = [(x, min(95, max(5, 92 - x * 3 + random.randint(-8, 8)))) for x in xs]
    else:
        pts = [(x, random.randint(10, 90)) for x in xs]
    best = ((0, 5), (30, 95)) if kind == "positive" else ((0, 92), (30, 2)) if kind == "negative" else None
    img = scatter_svg(pts, 30, 100, 5, 20, "Hours of practice", "Score", None, "Scatter graph")
    ans = {"positive": "Positive", "negative": "Negative", "none": "No correlation"}[kind]
    why = {"positive": "As one goes up, the other goes up too. The dots slope up.", "negative": "As one goes up, the other goes down. The dots slope down.", "none": "The dots are all over the place. There is no pattern."}[kind]
    return Q(f"Look at this scatter graph.{img}<p>What type of correlation does it show?</p>", ans, [], [why, f"Answer: <strong>{ans}</strong>"], opts=["Positive", "Negative", "No correlation"])
