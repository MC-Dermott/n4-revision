# National 4 Applications of Maths revision site

A static website, the National 4 version of `../n5-revision-site`. No server, no logins. Pupils' progress is saved in their own browser.
Open `site/index.html` (or `cd site && python3 -m http.server`), or upload the contents of `site/` to any static web host.

## What is on it
Learn (plain-English lessons with worked examples and a "check you've got it" question), Practice (by topic and skill), Gap Buster
(common mistakes), Test (timed, no help, marked with what to revise), Skill Gym (no-calculator number skills) and Results.
The pages are the N5 site's own code (`app.js`, `check.js`, `style.css`), so they behave the same way.

33 topics, 93 skills, about 1300 questions. Topics follow the SQA National 4 unit assessment packs in
`Nat4 Apps/References/SQA` (Geometry and Measures, Managing Finance and Statistics, Numeracy):
- **Numeracy**: percentages and VAT, fractions, ratio and proportion, time and timetables, speed-distance-time, currency, measures and scales, probability, charts and tables.
- **Finance and Statistics**: wages, overtime and payslips, budgeting, best buys and hire purchase, simple interest and loans, appreciation and depreciation, frequency tables, averages and range, comparing data, scatter graphs.
- **Geometry and Measure**: formulae, perimeter, area, volume, Pythagoras, gradient, scale and bearings, container packing (including first-fit), tolerance, time zones.

## Changing it
Everything is in `n4/` (standard library Python only, no app repo needed):
- `registry.py`: the list of topics and skills. Add a skill by writing a generator and listing it here.
- `numeracy.py`, `finance.py`, `stats.py`, `geometry.py`, `core.py`: the question generators. A generator builds text, answer, steps and worked solution
  from the same random numbers, so they cannot disagree. Raise `Skip` if the numbers do not work out. Pictures are inline SVG (`kit.py`).
- `lessons.py`: the lessons. Every skill must be in a lesson section (the export stops if one is missing). Keep the reading level low: short sentences, everyday words, a number example.
- `site/gaps.js`: Gap Buster areas.

    python3 export_bank.py      # rebuilds site/data/bank.js (seeded, so the same questions every time)
    node tests/test_site.js     # every answer marks itself right, options hold the answer, no stray text, lessons match skills
    python3 stress.py           # runs every generator 200 times looking for errors

Question wording rules: SQA-type contexts, generic names, "they" not "he/she", non-calculator numbers where the past material is non-calculator.
Money, times and decimals answers are checked by `check.js` (it accepts £, units and `07:30` / `0730`).

## Scaffolds and non-calculator work
- The **Scaffolds** page is the N5 site's own (`scaffolds.html`, copied by `export_bank.py` from `../n5-revision-site`).
- Skills listed in `NC_SKILLS` (registry.py) get a "(non-calculator)" copy with easy numbers (generators check `kit.NC`). The Skill Gym is always non-calculator.
- Every non-calculator question gets scaffold buttons under it (multiply = lattice, divide = bus stop, chimney sums for + and −, rounding number line),
  chosen by `tools_for()` in `export_bank.py` from the signs in the question and its working.

## Unit assessments (made up)
`n4/assessments.py` lists the papers: Numeracy, Managing Finance and Statistics, Geometry and Measures, and the Added Value Unit test
(Part 1 no calculator, with scaffold buttons; Part 2 calculator). Each has versions A and B (fixed seeds, so a paper never changes). Pupils sit them
on the **Unit assessments** page against the clock; about half marks is a pass, and results go in the Results page.

## Not on the N4 site yet (the N5 site has them)
Simulations and labs, "never miss" exam-frequency lists, past paper links and the live class question tools.
`site/stubs.js` gives the shared page code empty defaults for these. N4 has no equivalent of the N5 past-paper set yet.

## Publishing
Not published anywhere yet. To put it on GitHub Pages like the N5 site, make a repo, set `origin`, then `./deploy.sh`.
