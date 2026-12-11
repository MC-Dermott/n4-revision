"""Every topic and skill on the site, and the lessons that teach them.

A topic is (unit, name, [(skill name, generator)]).  A lesson section is (title, notes, examples, warnings, skills).
Notes use a tiny markup: "1. " numbered steps, "- " bullets, anything else is a paragraph.
Reading level: short sentences, everyday words, a number example.
"""
from . import core, finance, geometry, numeracy as nu, stats

NUM, FIN, GEO, CORE = "Numeracy", "Finance and Statistics", "Geometry and Measure", "Core Skills"

TOPICS = [
    (NUM, "Percentages", [("Percentage of an Amount", nu.pct_of_amount), ("VAT", nu.vat), ("Discounts and Sales", nu.discount),
                          ("Percentage Increase", nu.pct_increase), ("One Number as a Percentage", nu.pct_of_total)]),
    (NUM, "Fractions", [("Fraction of an Amount", nu.frac_of_amount), ("Simplifying Fractions", nu.frac_simplify),
                        ("Fractions, Decimals and Percentages", nu.frac_convert), ("Putting in Order", nu.frac_compare)]),
    (NUM, "Ratio and Proportion", [("Sharing in a Ratio", nu.ratio_share), ("Is the Share Right?", nu.ratio_check),
                                   ("Simplifying Ratios", nu.ratio_simplify), ("Direct Proportion", nu.proportion)]),
    (NUM, "Time", [("24-Hour Clock", nu.clock_convert), ("Length of a Journey", nu.time_taken), ("Arrival and Leaving Times", nu.time_find),
                   ("Reading a Timetable", nu.timetable)]),
    (NUM, "Speed, Distance and Time", [("Finding the Distance", nu.sdt_distance), ("Finding the Speed", nu.sdt_speed), ("Finding the Time", nu.sdt_time)]),
    (NUM, "Currency Exchange", [("Pounds to Foreign Money", nu.fx_to_foreign), ("Foreign Money to Pounds", nu.fx_to_pounds), ("Holiday Money", nu.fx_holiday)]),
    (NUM, "Measures", [("Reading a Scale", nu.read_ruler), ("Measuring Jars", nu.jar_question), ("Metric Units", nu.metric),
                       ("Weights and Totals", nu.weights), ("Temperatures", nu.temperature)]),
    (NUM, "Probability", [("Simple Probability", nu.prob_simple), ("Comparing Chances", nu.prob_compare)]),
    (NUM, "Charts and Tables", [("Reading Bar Charts", nu.bar_read), ("Pie Charts", nu.pie_question), ("Reading a Table", nu.table_best),
                                ("Choosing a Phone Contract", nu.phone_plans)]),

    (FIN, "Wages and Salaries", [("Pay from Rate and Salary", finance.wage_basic), ("Overtime", finance.wage_overtime), ("Payslips", finance.payslip),
                                 ("Commission", finance.commission)]),
    (FIN, "Budgeting", [("Income and Spending", finance.budget_total), ("Saving Up", finance.savings_goal), ("Yearly Costs", finance.yearly_cost)]),
    (FIN, "Best Buys and Deals", [("Holiday Costs", finance.holiday_cost), ("Deposit and Payments", finance.deposit_payments),
                                  ("Which Deal Is Cheaper?", finance.which_deal), ("Best Value", finance.best_buy)]),
    (FIN, "Interest and Loans", [("Simple Interest", finance.simple_interest), ("Loan Repayments", finance.loan_repay), ("Comparing Loans", finance.loan_compare)]),
    (FIN, "Appreciation and Depreciation", [("Value After One Year", finance.value_one_year), ("Value After Several Years", finance.value_years)]),
    (FIN, "Frequency Tables and Graphs", [("Counting Data", stats.freq_table), ("Reading a Frequency Table", stats.read_freq_table),
                                          ("Choosing a Graph", stats.choose_graph), ("Using a Bar Graph", stats.make_bar_graph)]),
    (FIN, "Averages and Range", [("Mean, Median, Mode and Range", stats.averages), ("Mean and Range Together", stats.mean_range)]),
    (FIN, "Comparing Data Sets", [("Comparing Two Sets", stats.compare_sets)]),
    (FIN, "Scatter Graphs", [("Types of Correlation", stats.correlation_type), ("Line of Best Fit", stats.scatter_read)]),

    (GEO, "Formulae", [("Using a Formula", geometry.formula_sub), ("Cooking Times", geometry.formula_time), ("Latest Start Time", geometry.formula_latest)]),
    (GEO, "Perimeter", [("Rectangles and Squares", geometry.perim_rect), ("L-Shapes", geometry.perim_l), ("Perimeter and Cost", geometry.perim_cost),
                        ("Circumference", geometry.circumference)]),
    (GEO, "Area", [("Rectangles, Squares and Triangles", geometry.area_basic), ("L-Shapes", geometry.area_composite), ("Circles", geometry.area_circle),
                   ("Painting Walls", geometry.paint_walls)]),
    (GEO, "Volume", [("Cuboids", geometry.vol_cuboid), ("Prisms and Cylinders", geometry.vol_prism), ("Capacity and Litres", geometry.vol_capacity)]),
    (GEO, "Pythagoras", [("Finding the Longest Side", geometry.pyth_hyp), ("Finding a Short Side", geometry.pyth_short), ("Pythagoras in Real Life", geometry.pyth_context)]),
    (GEO, "Gradient", [("Calculating a Gradient", geometry.gradient_calc), ("Ramps and Rules", geometry.gradient_ramp)]),
    (GEO, "Scale and Bearings", [("Maps and Scales", geometry.scale_map), ("Bearings", geometry.bearings)]),
    (GEO, "Container Packing", [("How Many Fit?", geometry.pack_fit), ("First-Fit Packing", geometry.first_fit)]),
    (GEO, "Tolerance", [("Outside the Tolerance", geometry.tol_outside), ("Tolerance Limits", geometry.tol_limits)]),
    (GEO, "Time Zones", [("Local Time", geometry.tz_local), ("Flight Times", geometry.tz_flight)]),

    (CORE, "Adding and Subtracting", [("Add and Subtract", core.add_sub)]),
    (CORE, "Multiplying", [("Multiply", core.mult)]),
    (CORE, "Dividing", [("Divide", core.divide)]),
    (CORE, "Decimals and Money", [("Add and Subtract Money", core.decimals_money), ("Multiply Money", core.money_times)]),
    (CORE, "Rounding", [("Round Whole Numbers", core.round_whole), ("Round Decimals", core.round_dp)]),
]

# Skills that also get a "(non-calculator)" copy with easy numbers. The Skill Gym (Core Skills) is always non-calculator.
NC_SKILLS = [
    ("Percentages", "Percentage of an Amount"), ("Percentages", "VAT"), ("Percentages", "Discounts and Sales"),
    ("Fractions", "Fraction of an Amount"), ("Ratio and Proportion", "Sharing in a Ratio"), ("Ratio and Proportion", "Direct Proportion"),
    ("Speed, Distance and Time", "Finding the Distance"), ("Measures", "Weights and Totals"), ("Measures", "Metric Units"),
    ("Wages and Salaries", "Pay from Rate and Salary"), ("Interest and Loans", "Simple Interest"), ("Perimeter", "Rectangles and Squares"),
    ("Area", "Rectangles, Squares and Triangles"), ("Volume", "Cuboids"), ("Budgeting", "Income and Spending"),
    ("Averages and Range", "Mean, Median, Mode and Range"), ("Tolerance", "Outside the Tolerance"),
]
