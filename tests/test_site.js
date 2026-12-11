/* Checks every question in site/data/bank.js: answers mark themselves right, wrong-answer notes never match the right answer,
   multiple-choice lists hold the answer, no stray 'undefined' / 'NaN' / 'e+' in the text, every lesson skill exists.
   Run: node tests/test_site.js */
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..", "site");
global.window = {};
eval(fs.readFileSync(path.join(root, "data/bank.js"), "utf8").replace("window.BANK", "global.BANK"));
const CHECK = require(path.join(root, "check.js"));
const bad = [];
let n = 0, parts = 0;
const parts_of = q => q.parts || [q];
const strip = h => h.replace(/<svg[\s\S]*?<\/svg>/g, " ").replace(/<[^>]+>/g, " ");
for (const t of BANK.topics) for (const l of t.levels) {
  const ids = new Set();
  for (const q of l.questions) {
    n++;
    const where = `${t.name} / ${l.name} / ${q.id}`;
    if (ids.has(q.id)) bad.push(`${where}: duplicate id`);
    ids.add(q.id);
    const text = strip([q.text, ...parts_of(q).map(p => p.text || ""), ...parts_of(q).flatMap(p => (p.sol || []).concat((p.steps || []).map(s => s.p)))].join(" "));
    if (/undefined|NaN|None|\be\+\d|\{|\}|\[object/.test(text)) bad.push(`${where}: stray text: ${(text.match(/.{20}(undefined|NaN|None|e\+\d|\{|\}|\[object).{20}/) || [""])[0]}`);
    for (const p of parts_of(q)) {
      parts++;
      if (p.a === undefined || p.a === "") { bad.push(`${where}: no answer`); continue; }
      const opts = { exact: t.exact };
      if (!CHECK.isCorrect(String(p.a), p.a, opts) && typeof p.a !== "string") bad.push(`${where}: its own answer ${p.a} is marked wrong`);
      if (typeof p.a === "string" && !CHECK.isCorrect(p.a, p.a, opts)) bad.push(`${where}: its own answer "${p.a}" is marked wrong`);
      if (p.opts) {
        if (!p.opts.includes(String(p.a))) bad.push(`${where}: options lack the answer`);
        if (new Set(p.opts).size !== p.opts.length) bad.push(`${where}: repeated option`);
      }
      if (!(p.sol || []).length) bad.push(`${where}: no worked solution`);
      for (const w of p.wrong || []) if (CHECK.isCorrect(String(w.v), p.a, opts) && typeof p.a === "number") bad.push(`${where}: wrong answer ${w.v} counts as right`);
      for (const s of p.steps || []) if (s.a === undefined || s.a === "") bad.push(`${where}: step without answer`);
      if (typeof p.a === "number" && !Number.isFinite(p.a)) bad.push(`${where}: answer not finite`);
      if (typeof p.a === "number" && p.a < 0 && !/temperature|°C/i.test(text)) bad.push(`${where}: negative answer ${p.a}`);
    }
  }
}
for (const lesson of BANK.lessons) for (const s of lesson.sections) for (const [tid, skill] of s.refs) {
  const t = BANK.topics.find(x => x.id === tid);
  if (!t || !t.levels.find(l => l.name === skill)) bad.push(`lesson ${lesson.title}: missing skill ${tid}/${skill}`);
}
for (const p of BANK.assessments) {
  const ids = new Set(BANK.topics.flatMap(t => t.levels.flatMap(l => l.questions.map(q => q.id))));
  for (const id of p.ids) if (!ids.has(id)) bad.push(`paper ${p.id}: missing question ${id}`);
  if (!p.calc) for (const id of p.ids) {
    const q = BANK.topics.flatMap(t => t.levels.flatMap(l => l.questions)).find(x => x.id === id);
    if (/√|π|compound/.test(JSON.stringify(q.text))) bad.push(`non-calculator paper ${p.id}: ${id} looks calculator-only`);
  }
}
const ncq = BANK.topics.flatMap(t => t.levels.filter(l => l.noncalc).flatMap(l => l.questions));
console.log(`${ncq.filter(q => q.tools).length} non-calculator questions carry scaffold buttons, ${BANK.assessments.length} practice papers`);
console.log(`${BANK.topics.length} topics, ${n} questions, ${parts} answers checked`);
if (bad.length) { console.log(bad.slice(0, 40).join("\n")); console.log(`${bad.length} problems`); process.exit(1); }
console.log("all good");
