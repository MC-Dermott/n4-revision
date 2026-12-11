"""Practice unit assessments (made up for this site, in the style of the SQA National 4 unit assessment packs).

Each paper is a fixed list of questions, one per item, drawn from the generators with a fixed seed so every pupil sees the same paper.
An item is (topic, skill) or (topic, skill, True) for the non-calculator version of the skill.
Version A and B of each paper use different numbers.
"""
NUMERACY = [
    ("Percentages", "VAT"), ("Percentages", "Discounts and Sales"), ("Fractions", "Fraction of an Amount"), ("Ratio and Proportion", "Sharing in a Ratio"),
    ("Ratio and Proportion", "Is the Share Right?"), ("Time", "Length of a Journey"), ("Time", "Arrival and Leaving Times"), ("Time", "Reading a Timetable"),
    ("Speed, Distance and Time", "Finding the Distance"), ("Currency Exchange", "Pounds to Foreign Money"), ("Measures", "Reading a Scale"),
    ("Measures", "Weights and Totals"), ("Measures", "Temperatures"), ("Probability", "Comparing Chances"), ("Charts and Tables", "Pie Charts"),
    ("Charts and Tables", "Reading a Table"), ("Charts and Tables", "Choosing a Phone Contract"),
]
FINANCE_STATS = [
    ("Wages and Salaries", "Overtime"), ("Wages and Salaries", "Payslips"), ("Budgeting", "Income and Spending"), ("Budgeting", "Saving Up"),
    ("Best Buys and Deals", "Holiday Costs"), ("Best Buys and Deals", "Deposit and Payments"), ("Currency Exchange", "Foreign Money to Pounds"),
    ("Interest and Loans", "Loan Repayments"), ("Interest and Loans", "Comparing Loans"), ("Appreciation and Depreciation", "Value After Several Years"),
    ("Frequency Tables and Graphs", "Counting Data"), ("Frequency Tables and Graphs", "Using a Bar Graph"), ("Scatter Graphs", "Line of Best Fit"),
    ("Averages and Range", "Mean and Range Together"), ("Comparing Data Sets", "Comparing Two Sets"),
]
GEOMETRY = [
    ("Formulae", "Cooking Times"), ("Formulae", "Latest Start Time"), ("Scale and Bearings", "Maps and Scales"), ("Scale and Bearings", "Bearings"),
    ("Container Packing", "How Many Fit?"), ("Container Packing", "First-Fit Packing"), ("Tolerance", "Outside the Tolerance"), ("Gradient", "Ramps and Rules"),
    ("Perimeter", "L-Shapes"), ("Perimeter", "Perimeter and Cost"), ("Area", "Circles"), ("Area", "Painting Walls"), ("Volume", "Capacity and Litres"),
    ("Volume", "Prisms and Cylinders"), ("Pythagoras", "Finding a Short Side"), ("Pythagoras", "Pythagoras in Real Life"), ("Time Zones", "Flight Times"),
]
AVU_PART1 = [
    ("Decimals and Money", "Add and Subtract Money"), ("Fractions", "Fraction of an Amount", True), ("Tolerance", "Outside the Tolerance", True),
    ("Interest and Loans", "Simple Interest", True), ("Averages and Range", "Mean, Median, Mode and Range", True), ("Percentages", "Percentage of an Amount", True),
    ("Measures", "Metric Units", True), ("Perimeter", "Rectangles and Squares", True), ("Ratio and Proportion", "Sharing in a Ratio", True),
    ("Budgeting", "Income and Spending", True),
]
AVU_PART2 = [
    ("Wages and Salaries", "Overtime"), ("Best Buys and Deals", "Which Deal Is Cheaper?"), ("Interest and Loans", "Loan Repayments"), ("Percentages", "VAT"),
    ("Speed, Distance and Time", "Finding the Time"), ("Time", "Length of a Journey"), ("Pythagoras", "Finding the Longest Side"), ("Area", "Painting Walls"),
    ("Volume", "Capacity and Litres"), ("Gradient", "Ramps and Rules"), ("Scatter Graphs", "Line of Best Fit"), ("Comparing Data Sets", "Comparing Two Sets"),
    ("Charts and Tables", "Pie Charts"), ("Currency Exchange", "Holiday Money"), ("Probability", "Comparing Chances"),
]

PAPERS = [
    ("numeracy", "Numeracy", "Numeracy", NUMERACY, 60, True, "A calculator is allowed."),
    ("finance-statistics", "Managing Finance and Statistics", "Finance and Statistics", FINANCE_STATS, 60, True, "A calculator is allowed."),
    ("geometry-measure", "Geometry and Measures", "Geometry and Measure", GEOMETRY, 60, True, "A calculator is allowed."),
    ("avu-part1", "Added Value Unit test: Part 1", "Added Value", AVU_PART1, 20, False, "No calculator. Use the scaffold buttons if you need help with the working."),
    ("avu-part2", "Added Value Unit test: Part 2", "Added Value", AVU_PART2, 40, True, "A calculator is allowed."),
]
VERSIONS = ["A", "B"]
