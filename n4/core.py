"""Number skills for the Skill Gym (no calculator). Answers must be exact."""
import random

from .kit import *


def add_sub():
    k = random.choice([2, 3, 4])
    a, bb = random.randint(10 ** (k - 1), 10 ** k - 1), random.randint(10 ** (k - 1), 10 ** k - 1)
    if random.random() < 0.5:
        return Q(f"{a:,} + {bb:,} =", a + bb, [], [f"{a:,} + {bb:,} = <strong>{a + bb:,}</strong>"], [])
    a, bb = max(a, bb), min(a, bb)
    return Q(f"{a:,} − {bb:,} =", a - bb, [], [f"{a:,} − {bb:,} = <strong>{a - bb:,}</strong>"], [])


def mult():
    kind = random.choice(["x1", "x10", "x2"])
    if kind == "x10":
        a, f = random.choice([3.4, 12, 0.7, 4.5, 26, 8.2]), random.choice([10, 100, 1000])
        return Q(f"{fnum(a)} × {f:,} =", a * f, [], [f"Move the digits {len(str(f)) - 1} place{'s' if f > 10 else ''} to the left: <strong>{fnum(a * f)}</strong>"], [])
    if kind == "x1":
        a, bb = random.randint(12, 99), random.randint(3, 9)
        return Q(f"{a} × {bb} =", a * bb, [], [f"{a} × {bb} = {a // 10 * 10} × {bb} + {a % 10} × {bb} = {a // 10 * 10 * bb} + {a % 10 * bb} = <strong>{a * bb}</strong>"], [])
    a, bb = random.randint(11, 40), random.randint(11, 25)
    return Q(f"{a} × {bb} =", a * bb, [], [f"{a} × {bb} = {a} × 10 + {a} × {bb - 10} = {a * 10} + {a * (bb - 10)} = <strong>{a * bb}</strong>"], [])


def divide():
    if random.random() < 0.5:
        d, ans = random.randint(3, 9), random.randint(12, 120)
        return Q(f"{d * ans} ÷ {d} =", ans, [], [f"{d * ans} ÷ {d} = <strong>{ans}</strong>"], [])
    a, f = random.choice([450, 3.6, 72, 1200, 8.5]), random.choice([10, 100])
    return Q(f"{fnum(a)} ÷ {f} =", a / f, [], [f"Move the digits {len(str(f)) - 1} place{'s' if f > 10 else ''} to the right: <strong>{fnum(a / f, 4)}</strong>"], [])


def decimals_money():
    a, bb = random.randint(100, 9999) / 100, random.randint(100, 9999) / 100
    if random.random() < 0.5:
        return Q(f"{money2(a)} + {money2(bb)} =", rnd(a + bb), [], [f"Line up the decimal points: {money2(a)} + {money2(bb)} = <strong>{money2(a + bb)}</strong>"], [])
    a, bb = max(a, bb), min(a, bb)
    return Q(f"{money2(a)} − {money2(bb)} =", rnd(a - bb), [], [f"{money2(a)} − {money2(bb)} = <strong>{money2(a - bb)}</strong>"], [])


def money_times():
    p, n = random.choice([1.25, 2.5, 0.75, 3.2, 4.8, 0.6]), random.randint(3, 12)
    return Q(f"{n} items cost {money2(p)} each. What is the total cost?", rnd(p * n), [], [f"{money2(p)} × {n} = <strong>{money2(p * n)}</strong>"], [(rnd(p + n), "multiply, don't add.")])


def round_whole():
    kind = random.choice(["10", "100", "1000"])
    n = random.randint(1000, 99999)
    f = int(kind)
    ans = int(rnd(n / f, 0) * f)
    return Q(f"Round {n:,} to the nearest {f:,}.", ans, [], [f"Look at the digit after the {f:,}s place. It decides: 5 or more rounds up.", f"<strong>{ans:,}</strong>"], [])


def round_dp():
    dp = random.choice([1, 2])
    n = round(random.uniform(1, 200), 4)
    ans = rnd(n, dp)
    return Q(f"Round {fnum(n, 4)} to {dp} decimal place{'s' if dp > 1 else ''}.", ans, [], [f"Look at the next digit. 5 or more rounds up.", f"<strong>{fnum(ans, dp)}</strong>"], [])
