"""National 4 Geometry and Measure: formulae, perimeter, area, volume, Pythagoras, gradient, scale and bearings, packing, tolerance, time zones."""
import math
import random

from . import kit as K
from .kit import *
from .numeracy import name

PI = math.pi


# =============================================================== Formulae

def formula_sub():
    kind = pick(["lin", "cost", "area"])
    if kind == "lin":
        a, c = pick([2, 3, 4, 5, 6, 8, 10, 12]), pick([5, 10, 15, 20, 25, 40])
        x = random.randint(2, 12)
        return Q(f"A formula is <strong>C = {a}n + {c}</strong>. Work out <strong>C</strong> when <strong>n = {x}</strong>.", a * x + c,
                 [(f"Multiply first: {a} × {x}", a * x), (f"Then add {c}", a * x + c)],
                 [f"C = {a} × {x} + {c}", f"C = {a * x} + {c} = <strong>{a * x + c}</strong>"],
                 [((a + c) * x, "do the multiplying first (BODMAS). Only the n is multiplied."), (a * x - c, "the formula says add.")])
    if kind == "cost":
        call, per = pick([40, 50, 60, 75]), pick([20, 25, 30, 35, 45])
        h = pick([1.5, 2, 2.5, 3, 4, 5])
        return Q(f"A plumber charges <strong>C = {per}h + {call}</strong>, where C is the cost in pounds and h is the hours worked. How much does a {fnum(h)}-hour job cost?", per * h + call,
                 [(f"Hours × rate: {per} × {fnum(h)}", per * h), (f"Add the call-out charge {call}", per * h + call)],
                 [f"C = {per} × {fnum(h)} + {call}", f"C = {fnum(per * h)} + {call} = <strong>£{fnum(per * h + call)}</strong>"],
                 [((per + call) * h, "only the hours are multiplied by the rate."), (per * h, "do not forget the call-out charge.")])
    l, w = random.randint(3, 15), random.randint(2, 9)
    return Q(f"The perimeter of a rectangle is <strong>P = 2l + 2w</strong>. Find P when <strong>l = {l}</strong> and <strong>w = {w}</strong>.", 2 * l + 2 * w,
             [(f"2 × {l}", 2 * l), (f"2 × {w}", 2 * w)], [f"P = 2 × {l} + 2 × {w} = {2 * l} + {2 * w} = <strong>{2 * l + 2 * w}</strong>"],
             [(l + w, "that is only half of the perimeter."), (2 * (l + w) * 2 if False else l * w, "that is the area, not the perimeter.")])


def formula_time():
    a, c = pick([20, 25, 30, 40, 45]), pick([15, 20, 30, 35, 40])
    w = pick([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6])
    T = a * w + c
    if T != int(T):
        raise Skip
    T = int(T)
    what = pick(["beef", "lamb", "chicken", "turkey"])
    return Q(f"The cooking time for a joint of {what} is given by <strong>T = {a}w + {c}</strong>, where w is the weight in kg and T is the time in minutes. How long, in hours and minutes, does a {fnum(w)} kg joint take?", hm(T),
             [(f"{a} × {fnum(w)}", a * w), (f"Add {c} to get the minutes", T)],
             [f"T = {a} × {fnum(w)} + {c} = {T} minutes", f"{T} minutes = <strong>{hm(T)}</strong>"],
             [(f"{T // 60} hours {int(T / 60 * 100) % 100} minutes", "the minutes are not decimals. Change the total minutes: ÷ 60 for the hours.")], dur=True)


def formula_latest():
    a, c = pick([20, 25, 30, 40, 45]), pick([15, 20, 30, 35, 40])
    w = pick([2, 3, 4, 5, 6])
    T = a * w + c
    finish = random.choice(range(12 * 60, 19 * 60, 15))
    start = finish - T
    return Q(f"The cooking time (in minutes) for a joint of meat is <strong>T = {a}w + {c}</strong>, where w is the weight in kg. A {w} kg joint must be cooked by {clock(finish)}. What is the latest time to put it in the oven? (24-hour time)", clock(start),
             [(f"Work out T: {a} × {w} + {c}", T), ("Count back from the finish time. Minutes to take off", T)],
             [f"T = {a} × {w} + {c} = {T} minutes = {hm(T)}", f"{clock(finish)} − {hm(T)} = <strong>{clock(start)}</strong>"],
             [(clock(finish - (T % 60) - 60 * (T // 60) + 100 if False else finish + T), "you must take the time OFF the finish time, not add it.")])


# =============================================================== Perimeter

def perim_rect():
    l, w = random.randint(4, 40), random.randint(3, 25)
    if K.NC:
        l, w = random.randint(4, 15), random.randint(3, 10)
    sq = random.random() < 0.25
    if sq:
        l = w
    what = pick(["garden", "playground", "swimming pool", "field", "classroom floor"])
    unit = pick(["m", "m", "cm"]) if not sq else "m"
    p = 2 * (l + w)
    t = f"A square {what} has sides of {l} {unit}. What is its perimeter?" if sq else f"A rectangular {what} is {l} {unit} long and {w} {unit} wide. What is its perimeter?"
    return Q(t + rect_svg(l, w, unit), p, [("Add all four sides", p)] if not sq else [(f"4 × {l}", p)],
             [f"{l} + {w} + {l} + {w} = <strong>{p} {unit}</strong>"] if not sq else [f"4 × {l} = <strong>{p} {unit}</strong>"],
             [(l + w, "that is only two sides. Go all the way round."), (l * w, "that is the area, not the perimeter.")])


def perim_l():
    W_, H_ = random.randint(6, 14), random.randint(6, 12)
    w, h = random.randint(2, W_ - 2), random.randint(2, H_ - 2)
    p = 2 * (W_ + H_)
    return Q(f"Find the perimeter of this L-shaped room (all the outside edges)." + l_shape_svg(W_, H_, w, h), p,
             [("Missing sides: the L-shape has the same perimeter as the big rectangle around it. 2 × (length + width)", p)],
             [f"Look at the big rectangle {W_} m by {H_} m.", "The notch cut out does not change the distance round the outside.", f"P = 2 × ({W_} + {H_}) = <strong>{p} m</strong>"],
             [(W_ + H_, "you need to go all the way round."), (W_ * H_, "that is the area, not the perimeter.")])


def perim_cost():
    l, w = random.randint(6, 30), random.randint(4, 20)
    price = pick([4.5, 6, 7.5, 12, 8.25, 15])
    gate = pick([0, 0, 1, 2, 3])
    perim = 2 * (l + w) - gate
    what = pick(["fencing", "edging", "skirting board", "decorative border"])
    t = f"{name()} is putting {what} all the way round a rectangular space {l} m by {w} m" + (f", except for a gap of {gate} m for a door" if gate else "") + f". {what.capitalize()} costs {money2(price)} per metre. How much will it cost?"
    steps = [("Perimeter", 2 * (l + w))] + ([(f"Take off the gap of {gate} m", perim)] if gate else []) + [(f"Multiply by the price per metre", rnd(perim * price))]
    return Q(t, rnd(perim * price), steps,
             [f"Perimeter = 2 × ({l} + {w}) = {2 * (l + w)} m"] + ([f"Length needed = {2 * (l + w)} − {gate} = {perim} m"] if gate else []) + [f"Cost = {perim} × {money2(price)} = <strong>{money2(perim * price)}</strong>"],
             [(perim, "that is the length. Now multiply by the price per metre."), (rnd(l * w * price), "that uses the area. You need the distance round the edge.")])


def circumference():
    d = random.choice([6, 8, 10, 12, 14, 20, 25, 30, 40, 50])
    use_r = random.random() < 0.4
    c = PI * d
    what = pick(["round table", "circular pond", "bike wheel", "drum", "round cake tin"])
    if use_r:
        return Q(f"A {what} has a radius of {fnum(d / 2)} cm. How far is it round the edge? Use π = 3.14 or the π button. Round your answer to 1 decimal place.", rnd(c, 1),
                 [("Find the diameter: 2 × radius", d), ("Circumference = π × diameter", rnd(c, 1))],
                 [f"Diameter = 2 × {fnum(d / 2)} = {d} cm", f"C = π × d = π × {d} = <strong>{fnum(rnd(c, 1))} cm</strong>"],
                 [(rnd(PI * d / 2, 1), "you used the radius. C = π × DIAMETER."), (rnd(PI * (d / 2) ** 2, 1), "that is the area formula, not circumference.")])
    return Q(f"A {what} has a diameter of {d} cm. How far is it round the edge? Use π = 3.14 or the π button. Round your answer to 1 decimal place.", rnd(c, 1),
             [(f"C = π × {d}", rnd(c, 1))], [f"C = π × d = π × {d} = <strong>{fnum(rnd(c, 1))} cm</strong>"],
             [(rnd(PI * d * d / 4, 1), "that is the area, not the circumference."), (rnd(PI * d / 2, 1), "the formula is π × d (the whole way across).")])


# =============================================================== Area

def area_basic():
    kind = pick(["rect", "tri", "sq"])
    if kind == "rect":
        l, w = random.randint(4, 30), random.randint(3, 20)
        if K.NC:
            l, w = random.randint(3, 12), random.randint(2, 9)
        return Q(f"Find the area of this rectangle." + rect_svg(l, w, "m"), l * w, [(f"{l} × {w}", l * w)], [f"Area = length × breadth = {l} × {w} = <strong>{l * w} m²</strong>"],
                 [(2 * (l + w), "that is the perimeter. Area = length × breadth.")])
    if kind == "sq":
        s = random.randint(3, 20)
        return Q(f"A square has sides of {s} cm. What is its area?", s * s, [], [f"Area = {s} × {s} = <strong>{s * s} cm²</strong>"], [(4 * s, "that is the perimeter."), (2 * s, "multiply the side by itself.")])
    b_, h = random.randint(4, 24), random.randint(3, 16)
    if (b_ * h) % 2:
        b_ += 1
    A = b_ * h / 2
    return Q(f"A triangle has a base of {b_} cm and a height of {h} cm. What is its area?", A, [(f"Base × height: {b_} × {h}", b_ * h), ("Half of that", A)],
             [f"Area = ½ × base × height = ½ × {b_} × {h} = <strong>{fnum(A)} cm²</strong>"], [(b_ * h, "a triangle is HALF of base × height.")])


def area_composite():
    W_, H_ = random.randint(6, 14), random.randint(6, 12)
    w, h = random.randint(2, W_ - 2), random.randint(2, H_ - 2)
    big, small = W_ * H_, w * h
    return Q(f"Find the area of this L-shaped room." + l_shape_svg(W_, H_, w, h), big - small,
             [(f"Area of the big rectangle: {W_} × {H_}", big), (f"Area of the missing corner: {w} × {h}", small), ("Take the corner away", big - small)],
             [f"Big rectangle = {W_} × {H_} = {big} m²", f"Missing corner = {w} × {h} = {small} m²", f"Area = {big} − {small} = <strong>{big - small} m²</strong>"],
             [(big, "you must take away the missing corner."), (big + small, "the corner is missing, so take it away.")])


def area_circle():
    r = random.choice([2, 3, 4, 5, 6, 7, 8, 10, 12, 15])
    use_d = random.random() < 0.4
    A = PI * r * r
    what = pick(["circular pond", "round table top", "pizza", "trampoline", "circular flowerbed"])
    if use_d:
        return Q(f"A {what} has a diameter of {2 * r} m. Work out its area. Use π = 3.14 or the π button. Round to 1 decimal place.", rnd(A, 1),
                 [("Radius = diameter ÷ 2", r), (f"Area = π × {r} × {r}", rnd(A, 1))],
                 [f"Radius = {2 * r} ÷ 2 = {r} m", f"A = π × r × r = π × {r} × {r} = <strong>{fnum(rnd(A, 1))} m²</strong>"],
                 [(rnd(PI * 4 * r * r, 1), "you used the diameter. Halve it to get the radius first."), (rnd(2 * PI * r, 1), "that is the circumference.")])
    return Q(f"A {what} has a radius of {r} m. Work out its area. Use π = 3.14 or the π button. Round to 1 decimal place.", rnd(A, 1),
             [(f"Area = π × {r} × {r}", rnd(A, 1))], [f"A = π × r × r = π × {r} × {r} = <strong>{fnum(rnd(A, 1))} m²</strong>"],
             [(rnd(PI * 2 * r, 1), "that is the circumference. For area, use r × r."), (rnd(PI * r, 1), "you must square the radius: r × r.")])


def paint_walls():
    l, w, h = random.choice([5, 6, 7, 8]), random.choice([3, 4, 5]), random.choice([2.4, 2.5, 2.6])
    door, win = random.choice([1.6, 1.8, 2]), random.choice([1.2, 2, 2.4])
    walls = rnd(2 * (l + w) * h - door - win, 2)
    cover = random.choice([10, 12, 15, 16])
    litres = walls / cover
    tins = math.ceil(litres)
    price = random.choice([7.5, 8.5, 9, 11.5, 12])
    return Multi(f"{name()} is painting the walls of a bedroom. The room is {l} m long, {w} m wide and {fnum(h)} m high. The door and window together are {fnum(door + win)} m² and are not painted. One litre of paint covers {cover} m². Paint is sold in 1 litre tins at {money2(price)} each.", [
        ("(a)", Q("What is the area of the walls to be painted?", walls, [("Perimeter of the floor: 2 × (l + w)", 2 * (l + w)), ("Area of all four walls: perimeter × height", rnd(2 * (l + w) * h, 2))],
                  [f"Perimeter = 2 × ({l} + {w}) = {2 * (l + w)} m", f"Walls = {2 * (l + w)} × {fnum(h)} = {fnum(2 * (l + w) * h)} m²", f"Take off the door and window: {fnum(2 * (l + w) * h)} − {fnum(door + win)} = {fnum(walls)} m²"], [(rnd(2 * (l + w) * h, 2), "take off the door and window.")])),
        ("(b)", Q("How many litres of paint are needed?", rnd(litres, 2), [], [f"{fnum(walls)} ÷ {cover} = {fnum(litres)} litres"], [(rnd(walls * cover, 2), "divide by the coverage, don't multiply.")])),
        ("(c)", Q("How many tins must be bought?", tins, [], [f"{fnum(litres)} litres, but tins hold 1 litre each.", f"Round UP to <strong>{tins} tins</strong>."], [(math.floor(litres), "round UP. You cannot buy part of a tin.")])),
        ("(d)", Q("What is the total cost of the paint?", rnd(tins * price), [], [f"{tins} × {money2(price)} = <strong>{money2(tins * price)}</strong>"], []))])


# =============================================================== Volume

def vol_cuboid():
    l, w, h = random.randint(3, 20), random.randint(2, 12), random.randint(2, 10)
    if K.NC:
        l, w, h = random.randint(2, 10), random.randint(2, 5), random.randint(2, 5)
    what = pick(["fish tank", "toolbox", "shoe box", "storage crate", "paddling pool"])
    return Q(f"A {what} is a cuboid. Find its volume." + cuboid_svg(l, w, h), l * w * h, [(f"{l} × {w}", l * w), (f"× {h}", l * w * h)],
             [f"V = l × w × h = {l} × {w} × {h} = <strong>{l * w * h} cm³</strong>"], [(l + w + h, "multiply, don't add."), (2 * (l * w + w * h + l * h), "that is the surface area.")])


def vol_prism():
    kind = pick(["tri", "cyl"])
    if kind == "tri":
        b_, h, L = random.randint(3, 12), random.randint(2, 10), random.randint(5, 25)
        if (b_ * h) % 2:
            b_ += 1
        A = b_ * h // 2
        return Q(f"A tent is a triangular prism. The triangle at the end has a base of {b_} m and a height of {h} m. The tent is {L} m long. Find its volume.", A * L,
                 [(f"Area of the triangle: ½ × {b_} × {h}", A), (f"Volume = area × length: {A} × {L}", A * L)],
                 [f"Area of end = ½ × {b_} × {h} = {A} m²", f"V = area × length = {A} × {L} = <strong>{A * L} m³</strong>"], [(b_ * h * L, "the triangle is HALF of base × height.")])
    r, h = random.choice([2, 3, 4, 5, 6, 8, 10]), random.choice([5, 8, 10, 12, 15, 20])
    V = PI * r * r * h
    thing = pick(["water tank", "tin of beans", "oil drum", "paint tin"])
    return Q(f"A {thing} is a cylinder with a radius of {r} cm and a height of {h} cm. Work out its volume. Use π = 3.14 or the π button. Round to the nearest whole number.", rnd(V, 0),
             [(f"Area of the circle: π × {r} × {r}", rnd(PI * r * r, 2)), (f"× height {h}", rnd(V, 0))],
             [f"Area of base = π × {r}² = {fnum(PI * r * r)} cm²", f"V = {fnum(PI * r * r)} × {h} = <strong>{fnum(rnd(V, 0))} cm³</strong>"],
             [(rnd(2 * PI * r * h, 0), "that is not the volume formula. V = π × r² × h."), (rnd(PI * r * h, 0), "you forgot to square the radius.")])


def vol_capacity():
    kind = pick(["tank", "candle", "cartons"])
    if kind == "tank":
        l, w, h = random.choice([40, 50, 60, 80, 100]), random.choice([20, 30, 40, 50]), random.choice([20, 30, 40, 50])
        V = l * w * h
        return Q(f"A fish tank is {l} cm long, {w} cm wide and {h} cm high. How many litres of water does it hold when full? (1000 cm³ = 1 litre)", V / 1000,
                 [("Volume in cm³", V), ("Divide by 1000 to get litres", V / 1000)],
                 [f"V = {l} × {w} × {h} = {V} cm³", f"{V} ÷ 1000 = <strong>{fnum(V / 1000)} litres</strong>"], [(V, "that is cm³. Divide by 1000 for litres.")])
    if kind == "candle":
        s, h = random.choice([4, 5, 6]), random.choice([10, 12, 15])
        tub = random.choice([5, 8, 10, 12])
        Vc = s * s * h
        n = (tub * 1000) // Vc
        return Q(f"{name()} makes candles. Each candle has a square base of {s} cm and a height of {h} cm. Wax comes in {tub} litre tubs. How many whole candles can be made from one tub? (1000 cm³ = 1 litre)", n,
                 [("Volume of one candle", Vc), (f"Wax in the tub in cm³: {tub} × 1000", tub * 1000), ("Divide the wax by the volume of one candle", rnd(tub * 1000 / Vc, 2))],
                 [f"One candle: {s} × {s} × {h} = {Vc} cm³", f"One tub: {tub} × 1000 = {tub * 1000} cm³", f"{tub * 1000} ÷ {Vc} = {fnum(tub * 1000 / Vc)}", f"Only whole candles count: <strong>{n}</strong>"],
                 [(n + 1, "round DOWN. You cannot make part of a candle.")])
    bl, bw, bh = random.choice([60, 80, 90]), random.choice([40, 50, 60]), random.choice([40, 50, 60])
    cl, cw, ch = random.choice([10, 20]), random.choice([10, 20]), random.choice([10, 20])
    if bl % cl or bw % cw or bh % ch:
        raise Skip
    n = (bl // cl) * (bw // cw) * (bh // ch)
    return Q(f"Small cartons measure {cl} cm by {cw} cm by {ch} cm. How many fit in a box that measures {bl} cm by {bw} cm by {bh} cm?", n,
             [("Volume of the box", bl * bw * bh), ("Volume of one carton", cl * cw * ch)],
             [f"Box: {bl} × {bw} × {bh} = {bl * bw * bh} cm³", f"Carton: {cl} × {cw} × {ch} = {cl * cw * ch} cm³", f"{bl * bw * bh} ÷ {cl * cw * ch} = <strong>{n}</strong>"], [])


# =============================================================== Pythagoras

TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 12, 15), (20, 21, 29), (12, 16, 20), (9, 40, 41), (15, 20, 25)]


def pyth_hyp():
    a, bb = random.randint(3, 20), random.randint(3, 20)
    if a == bb:
        raise Skip
    c = math.hypot(a, bb)
    ans = rnd(c, 1)
    return Q(f"Find the length of the longest side (the hypotenuse). Round your answer to 1 decimal place." + right_triangle_svg(a, bb, c, hidden="c"), ans,
             [(f"Square the two short sides: {a}² + {bb}²", a * a + bb * bb), ("Square root of that", ans)],
             [f"c² = a² + b² = {a}² + {bb}² = {a * a} + {bb * bb} = {a * a + bb * bb}", f"c = √{a * a + bb * bb} = <strong>{fnum(ans)} cm</strong>"],
             [(a * a + bb * bb, "that is c². Now take the square root."), (a + bb, "you cannot just add the two sides.")])


def pyth_short():
    t = pick(TRIPLES)
    a, bb, c = t
    if random.random() < 0.5:
        a, bb = bb, a
    shown = pick(["a", "b"])
    ans = bb if shown == "a" else a
    known = a if shown == "a" else bb
    x = rnd(math.sqrt(c * c - known * known), 1)
    if random.random() < 0.5:
        # non-triple: use a different c to get a decimal answer
        c = random.randint(known + 2, known + 12)
        ans = rnd(math.sqrt(c * c - known * known), 1)
    hide = "b" if shown == "a" else "a"
    img = right_triangle_svg(known if shown == "a" else ans, ans if shown == "a" else known, c, hidden=hide)
    return Q(f"Find the length of the missing short side. Round to 1 decimal place if you need to." + img, ans,
             [(f"{c}² − {known}²", c * c - known * known), ("Square root of that", ans)],
             [f"The longest side is {c}. Take away: x² = {c}² − {known}² = {c * c} − {known * known} = {c * c - known * known}", f"x = √{c * c - known * known} = <strong>{fnum(ans)} cm</strong>"],
             [(rnd(math.sqrt(c * c + known * known), 1), "when a SHORT side is missing, you subtract the squares."), (c * c - known * known, "that is x². Take the square root.")])


def pyth_context():
    kind = pick(["ladder", "diag", "shortcut"])
    if kind == "ladder":
        base, wall = random.randint(1, 3), random.randint(3, 8)
        L = math.hypot(base, wall)
        return Q(f"A ladder stands {base} m from the bottom of a wall and reaches {wall} m up it. How long is the ladder? Round to 1 decimal place." + ladder_svg(base, wall, L, "hyp"), rnd(L, 1),
                 [(f"{base}² + {wall}²", base ** 2 + wall ** 2), ("Square root", rnd(L, 1))],
                 [f"L² = {base}² + {wall}² = {base ** 2 + wall ** 2}", f"L = √{base ** 2 + wall ** 2} = <strong>{fnum(rnd(L, 1))} m</strong>"], [(base ** 2 + wall ** 2, "take the square root.")])
    if kind == "diag":
        l, w = random.choice([(40, 30), (80, 60), (120, 90), (50, 120), (24, 70), (60, 80), (90, 160)])
        d = math.hypot(l, w)
        ans = rnd(d, 1)
        return Q(f"A TV screen is {l} cm wide and {w} cm high. How long is the diagonal of the screen? Round to 1 decimal place if you need to.", ans,
                 [(f"{l}² + {w}²", l * l + w * w), ("Square root", ans)], [f"d² = {l}² + {w}² = {l * l + w * w}", f"d = √{l * l + w * w} = <strong>{fnum(ans)} cm</strong>"], [(l * l + w * w, "that is d². Take the square root.")])
    a, bb, c = pick(TRIPLES)
    who = name()
    return Q(f"{who} walks {a} m east and then {bb} m north to get across a field. {who} could walk straight across instead. How many metres shorter is the straight route?", a + bb - c,
             [("Straight distance: √(a² + b²)", c), (f"Walking the sides: {a} + {bb}", a + bb)],
             [f"Straight route: √({a}² + {bb}²) = √{a * a + bb * bb} = {c} m", f"Round the sides: {a} + {bb} = {a + bb} m", f"Difference = {a + bb} − {c} = <strong>{a + bb - c} m</strong>"], [(c, "that is the straight distance. Find how much SHORTER it is.")])


# =============================================================== Gradient

def gradient_calc():
    v, h = random.randint(1, 12), random.randint(4, 60)
    if v >= h:
        raise Skip
    g = v / h
    f = math.gcd(v, h)
    what = pick(["a ramp", "a hill road", "a roof", "a ski slope"])
    dec = random.random() < 0.5
    if dec:
        for _ in range(100):
            h = pick([5, 8, 10, 20, 25, 40, 50, 100])
            v = random.randint(1, h - 1)
            if round(v / h, 3) == v / h:
                break
        g = v / h
        return Q(f"{what.capitalize()} rises {v} m over a horizontal distance of {h} m. Work out the gradient as a decimal.", g,
                 [("Gradient = vertical height ÷ horizontal distance", g)], [f"Gradient = {v} ÷ {h} = <strong>{fnum(g, 3)}</strong>"], [(h / v, "vertical ÷ horizontal. You divided the other way."), (g * 100, "that is a percentage. Give the decimal.")])
    return Q(f"{what.capitalize()} rises {v} m over a horizontal distance of {h} m. Write the gradient as a fraction in its simplest form.", f"{v // f}/{h // f}",
             [("Gradient = vertical height ÷ horizontal distance", f"{v}/{h}")], [f"Gradient = vertical/horizontal = {v}/{h}" + (f" = {v // f}/{h // f}" if f > 1 else "")], [])


GENTLE = [(9, 40, 41), (11, 60, 61), (12, 35, 37), (7, 24, 25), (5, 12, 13), (16, 63, 65), (20, 99, 101), (28, 45, 53), (33, 56, 65), (39, 80, 89), (48, 55, 73)]


def gradient_ramp():
    h0, hor0, hyp0 = pick(GENTLE)
    k = pick([1, 2, 5, 10]) if hor0 < 50 else pick([1, 2])
    h, hor, hyp = h0 * k, hor0 * k, hyp0 * k
    g = h / hor
    limit = pick([x for x in (0.1, 0.15, 0.2, 0.25, 0.26, 0.3, 0.5) if abs(x - g) > 0.02])
    ok = g <= limit
    return Multi(f"A ramp for wheelchairs must have a gradient of no more than {limit}. A ramp is {hyp} cm long along the slope and {hor} cm along the ground, as shown." + right_triangle_svg(hor, h, hyp, unit="cm", hidden="b"), [
        ("(a)", Q("Work out the vertical height of the ramp, in cm.", h, [(f"{hyp}² − {hor}²", hyp * hyp - hor * hor)],
                  [f"h² = {hyp}² − {hor}² = {hyp * hyp} − {hor * hor} = {hyp * hyp - hor * hor}", f"h = √{hyp * hyp - hor * hor} = {h} cm"], [(hyp * hyp - hor * hor, "take the square root."), (rnd(math.sqrt(hyp * hyp + hor * hor), 1), "the sloping side is the longest, so you subtract.")])),
        ("(b)", Q("Work out the gradient of the ramp. Round to 2 decimal places.", rnd(g, 2), [], [f"Gradient = {h} ÷ {hor} = {fnum(g, 3)}"], [(rnd(h / hyp, 2), "use the horizontal distance, not the sloping side.")])),
        ("(c)", Q("Does the ramp meet the rule?", "Yes" if ok else "No", [], [f"The gradient is {fnum(g, 2)}.", f"The rule says no more than {limit}.", f"{fnum(g, 2)} is {'less than' if g <= limit else 'more than'} {limit}, so the answer is <strong>{'Yes' if ok else 'No'}</strong>."], opts=["Yes", "No"]))])


# =============================================================== Scale and bearings

def scale_map():
    kind = pick(["real", "draw", "map"])
    if kind == "real":
        sc = pick([(1, "cm", 2, "km"), (1, "cm", 5, "km"), (1, "cm", 10, "km"), (1, "cm", 50, "m"), (1, "cm", 20, "m")])
        d = random.choice([3.5, 4, 5.5, 7, 8.5, 12, 6, 9.2])
        ans = d * sc[2]
        return Q(f"On a map, 1 cm represents {sc[2]} {sc[3]}. Two places are {fnum(d)} cm apart on the map. What is the real distance between them?", ans,
                 [(f"Multiply by {sc[2]}", ans)], [f"{fnum(d)} × {sc[2]} = <strong>{fnum(ans)} {sc[3]}</strong>"], [(rnd(d / sc[2], 2), "multiply the map distance by the scale.")])
    if kind == "draw":
        sc = pick([(1, 5, "km"), (1, 10, "km"), (1, 2, "km"), (1, 20, "m"), (1, 50, "m")])
        n = sc[1]
        real = n * pick([3, 4, 5, 6, 7, 8, 2.5, 3.5])
        ans = real / n
        return Q(f"A scale drawing uses the scale 1 cm to {n} {sc[2]}. A real distance is {fnum(real)} {sc[2]}. How long is it on the drawing?", ans,
                 [(f"Divide by {n}", ans)], [f"{fnum(real)} ÷ {n} = <strong>{fnum(ans)} cm</strong>"], [(real * n, "going from real to drawing, divide.")])
    ratio = pick([25000, 50000, 100000, 20000])
    d = pick([2, 3, 4, 5, 6, 8, 10])
    km = d * ratio / 100000
    return Q(f"A map has a scale of 1 : {ratio:,}. A path measures {d} cm on the map. How far is the path in real life, in kilometres?", km,
             [(f"Real distance in cm: {d} × {ratio}", d * ratio), ("Change cm to km: ÷ 100 000", km)],
             [f"{d} × {ratio:,} = {d * ratio:,} cm", f"100 000 cm = 1 km, so {d * ratio:,} ÷ 100 000 = <strong>{fnum(km)} km</strong>"], [(d * ratio / 100, "that is metres. Divide by 1000 more for km.")])


def bearings():
    kind = pick(["back", "compass", "back"])
    if kind == "compass":
        d = pick([("North", 0), ("North East", 45), ("East", 90), ("South East", 135), ("South", 180), ("South West", 225), ("West", 270), ("North West", 315)])
        return Q(f"What is the three-figure bearing of {d[0]}? (Type it as a number, like 045)", d[1],
                 [], ["Bearings are measured clockwise from North.", "North = 000°, East = 090°, South = 180°, West = 270°.", f"{d[0]} = <strong>{d[1]:03d}°</strong>"], [])
    b0 = random.choice([x for x in range(10, 350, 5) if x != 180])
    back = (b0 + 180) % 360
    thing = pick(["A boat sails", "A hiker walks", "A plane flies"])
    return Q(f"{thing} from A to B on a bearing of {b0:03d}°. What is the bearing from B back to A? (Type a number, like 045)", back,
             [(f"{'Add' if b0 < 180 else 'Take away'} 180", back)],
             [f"The way back is the opposite direction: {b0} {'+' if b0 < 180 else '−'} 180 = <strong>{back:03d}°</strong>"], [(b0, "that is the bearing going out."), (abs(b0 - 90) % 360, "to go back, add or take away 180.")])


# =============================================================== Container packing

def pack_fit():
    a, bb = random.choice([(13.5, 20), (4.5, 8), (6, 15), (7.5, 10), (12, 18), (2.5, 9), (30, 40), (22.5, 25)])
    A, B_ = random.choice([80, 90, 120, 150, 180, 240]), random.choice([20, 30, 36, 45, 60, 72])
    way1 = math.floor(A / a) * math.floor(B_ / bb)
    way2 = math.floor(A / bb) * math.floor(B_ / a)
    if way1 == way2 or way1 == 0 or way2 == 0:
        raise Skip
    best = "Way 1" if way1 > way2 else "Way 2"
    return Multi(f"Boxes of tea measure {fnum(a)} cm by {fnum(bb)} cm. {name()} wants to fit as many as possible on a shelf that is {A} cm long and {B_} cm deep.", [
        ("(a)", Q(f"Way 1: boxes with the {fnum(a)} cm side along the {A} cm length. How many fit?", way1,
                  [(f"{A} ÷ {fnum(a)} (whole number)", math.floor(A / a)), (f"{B_} ÷ {fnum(bb)} (whole number)", math.floor(B_ / bb))],
                  [f"Along: {A} ÷ {fnum(a)} = {fnum(A / a)}, so {math.floor(A / a)} fit.", f"Deep: {B_} ÷ {fnum(bb)} = {fnum(B_ / bb)}, so {math.floor(B_ / bb)} fit.", f"{math.floor(A / a)} × {math.floor(B_ / bb)} = <strong>{way1}</strong>"], [])),
        ("(b)", Q(f"Way 2: boxes with the {fnum(bb)} cm side along the {A} cm length. How many fit?", way2,
                  [(f"{A} ÷ {fnum(bb)} (whole number)", math.floor(A / bb)), (f"{B_} ÷ {fnum(a)} (whole number)", math.floor(B_ / a))],
                  [f"Along: {A} ÷ {fnum(bb)} = {fnum(A / bb)}, so {math.floor(A / bb)} fit.", f"Deep: {B_} ÷ {fnum(a)} = {fnum(B_ / a)}, so {math.floor(B_ / a)} fit.", f"{math.floor(A / bb)} × {math.floor(B_ / a)} = <strong>{way2}</strong>"], [])),
        ("(c)", Q("Which way fits the most?", best, [], [f"Way 1 = {way1}, Way 2 = {way2}.", f"<strong>{best}</strong> fits more."], opts=["Way 1", "Way 2"]))])


def first_fit():
    cap = random.choice([10, 12, 15, 20, 25])
    n = random.randint(6, 9)
    items = [random.randint(2, cap - 3) for _ in range(n)]
    bins = []
    for it in items:
        for bn in bins:
            if sum(bn) + it <= cap:
                bn.append(it)
                break
        else:
            bins.append([it])
    thing = pick([("planks", "m", "lengths of wood", "length")], )
    thing = pick([("pieces of pipe", "m", "5 m", "pipes"), ("files", "MB", "disks", "disks")]) if False else ("pieces", "", "", "")
    unit = pick(["m", "kg", "MB"])
    cont = {"m": "lengths of wood", "kg": "crates", "MB": "memory sticks"}[unit]
    sol = ["Take each item in order and put it in the first container it fits in."]
    tmp = []
    for it in items:
        for k, bn in enumerate(tmp):
            if sum(bn) + it <= cap:
                bn.append(it)
                sol.append(f"{it}: goes in container {k + 1} (now {sum(bn)})")
                break
        else:
            tmp.append([it])
            sol.append(f"{it}: needs a new container, number {len(tmp)}")
    sol.append(f"Containers needed: <strong>{len(bins)}</strong>")
    return Q(f"Items are packed using the <strong>first-fit</strong> method: take them in the order given and put each one in the first container it fits in. Each container holds {cap} {unit}. Items: <strong>{', '.join(map(str, items))}</strong> ({unit}). How many containers are needed?",
             len(bins), [], sol, [(math.ceil(sum(items) / cap), "that is the smallest number possible by total size. First-fit follows the order given and can need more.")])


# =============================================================== Tolerance

def tol_outside():
    target = random.choice([40, 50, 100, 250, 500])
    t = random.choice([1, 2, 3, 5]) if target <= 100 else random.choice([5, 10, 20])
    vals = [target + random.randint(-t - 4, t + 4) for _ in range(random.randint(6, 8))]
    outside = [v for v in vals if v < target - t or v > target + t]
    if not outside:
        raise Skip
    thing = pick([("boxes of nails", "nails per box"), ("bags of sugar", "g per bag"), ("planks", "cm long")])
    return Q(f"A sample of {thing[0]} has these measurements ({thing[1]}): <strong>{', '.join(map(str, vals))}</strong>. The target is {target} ± {t}. How many are outside the tolerance?", len(outside),
             [("Smallest allowed: target − tolerance", target - t), ("Largest allowed: target + tolerance", target + t)],
             [f"Allowed: {target - t} to {target + t}", "Outside: " + (", ".join(map(str, outside))), f"That is <strong>{len(outside)}</strong>."], [(len(vals) - len(outside), "that is how many are inside.")])


def tol_limits():
    target = random.choice([20, 45, 50, 75, 150, 200, 1000])
    t = random.choice([0.5, 1, 2, 2.5, 5]) if target <= 200 else random.choice([5, 10, 25])
    thing = pick([("bolt", "mm"), ("pipe", "cm"), ("bag of flour", "g"), ("bottle of juice", "ml")])
    meas = target + random.choice([-1, 1, 0.5, -0.5, 2, -2, 3]) * t
    ok = target - t <= meas <= target + t
    return Multi(f"A {thing[0]} should be {fnum(target)} {thing[1]} ± {fnum(t)} {thing[1]}.", [
        ("(a)", Q("What is the smallest size allowed?", target - t, [], [f"{fnum(target)} − {fnum(t)} = {fnum(target - t)} {thing[1]}"], [(target + t, "the smallest takes the tolerance away.")])),
        ("(b)", Q("What is the largest size allowed?", target + t, [], [f"{fnum(target)} + {fnum(t)} = {fnum(target + t)} {thing[1]}"], [(target - t, "the largest adds the tolerance on.")])),
        ("(c)", Q(f"A {thing[0]} measures {fnum(meas)} {thing[1]}. Is it within the tolerance?", "Yes" if ok else "No", [], [f"Allowed: {fnum(target - t)} to {fnum(target + t)}.", f"{fnum(meas)} is {'inside' if ok else 'outside'} that range: <strong>{'Yes' if ok else 'No'}</strong>."], opts=["Yes", "No"]))])


# =============================================================== Time zones

PLACES = [("Spain", 1), ("Greece", 2), ("Turkey", 3), ("Dubai", 4), ("New York", -5), ("Chicago", -6), ("Los Angeles", -8), ("Sydney", 10), ("Cairo", 2), ("Delhi", 5.5)]


def tz_local():
    place, off = random.choice([p for p in PLACES if p[1] == int(p[1])])
    t = random.randrange(6 * 60, 20 * 60, 15)
    ans = t + off * 60
    return Q(f"It is {clock(t)} in Scotland. {place} is {abs(off)} hour{'s' if abs(off) > 1 else ''} {'ahead of' if off > 0 else 'behind'} Scotland. What time is it in {place}? (24-hour time)", clock(ans),
             [(f"{'Add' if off > 0 else 'Take away'} {abs(off)} hour{'s' if abs(off) > 1 else ''}", clock(ans))],
             [f"{place} is {'ahead, so ADD' if off > 0 else 'behind, so TAKE AWAY'} {abs(off)} hours.", f"{clock(t)} {'+' if off > 0 else '−'} {abs(off)} h = <strong>{clock(ans)}</strong>"],
             [(clock(t - off * 60), "ahead means add, behind means take away.")])


def tz_flight():
    place, off = random.choice([p for p in PLACES if p[1] == int(p[1]) and p[1] in (1, 2, 3, 4, -5, -6)])
    dep = random.randrange(6 * 60, 14 * 60, 15)
    fl = random.randrange(2 * 60, 9 * 60 + 1, 15)
    arr_uk = dep + fl
    arr = arr_uk + off * 60
    return Q(f"A flight leaves Glasgow at {clock(dep)}. The flight takes {hm(fl)}. {place} is {abs(off)} hour{'s' if abs(off) > 1 else ''} {'ahead of' if off > 0 else 'behind'} Scotland. What is the local time when it lands? (24-hour time)", clock(arr),
             [("Arrival time in Scotland time", clock(arr_uk)), (f"Change to {place} time", clock(arr))],
             [f"{clock(dep)} + {hm(fl)} = {clock(arr_uk)} (Scotland time)", f"{place} is {'ahead: add' if off > 0 else 'behind: take away'} {abs(off)} hours: <strong>{clock(arr)}</strong>"],
             [(clock(arr_uk), "that is the time in Scotland. Change it to local time.")])
