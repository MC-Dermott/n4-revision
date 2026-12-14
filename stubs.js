/* The N5 site has optional extras (simulations, past paper links, never-miss lists). The N4 site does not use them yet:
   these empty defaults let the shared page code run without them. */
window.EXTRAS = window.EXTRAS || {};
window.SIMS = window.SIMS || {};
window.SKILL_LABS = window.SKILL_LABS || {};
window.STATS_LABS = window.STATS_LABS || [];
window.NUMERACY_LABS = window.NUMERACY_LABS || [];
window.GEOMETRY_LABS = window.GEOMETRY_LABS || [];
window.PROPORTION = window.PROPORTION || {tableFor: () => null, render: () => {}};
window.NEVER_MISS = window.NEVER_MISS || {items: [], first: 2018, years: 0};
