#!/usr/bin/env python3
"""Build site/data/bank.js for the National 4 revision site.

    python3 export_bank.py

Questions come from the generators in n4/ (numbers are random but seeded, so a rebuild gives the same bank).
Lessons come from n4/lessons.py. Needs only the Python standard library.
"""
import hashlib
import html
import json
import random
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from n4.kit import Skip
from n4.lessons import LESSONS
from n4.registry import TOPICS, CORE

PER_LEVEL = 14
TRIES = 400
SEED = 4040


def slug(*bits):
    return re.sub(r"[^a-z0-9]+", "-", " ".join(bits).lower()).strip("-")


def inline(t):
    t = html.escape(str(t), quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)


def md(text):
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        s = lines[i].strip()
        if re.match(r"\d+\.\s", s):
            items = []
            while i < len(lines) and re.match(r"\d+\.\s", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s", "", lines[i].strip())); i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>")
        elif s.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:]); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
        elif s:
            out.append(f"<p>{inline(s)}</p>"); i += 1
        else:
            i += 1
    return "".join(out)


def key_of(q):
    return json.dumps([q["text"], q.get("a"), [(p["text"], p.get("a")) for p in q.get("parts", [])]], default=str)


def make_level(unit, topic, skill, fn):
    random.seed(f"{SEED}-{topic}-{skill}")
    seen, qs = set(), []
    for _ in range(TRIES):
        if len(qs) >= PER_LEVEL:
            break
        try:
            q = fn()
        except Skip:
            continue
        if q is None:
            continue
        k = key_of(q)
        if k in seen:
            continue
        seen.add(k)
        q["id"] = slug(unit, topic, skill) + "-" + hashlib.sha1(k.encode()).hexdigest()[:8]
        qs.append(q)
    if len(qs) < 8:
        raise RuntimeError(f"{topic} / {skill}: only {len(qs)} questions")
    return qs


def main():
    topics, total = [], 0
    for unit, name, levels in TOPICS:
        entry = {"id": slug(unit, name), "unit": unit, "name": name, "gym": unit == CORE, "exact": unit == CORE, "levels": []}
        for skill, fn in levels:
            qs = make_level(unit, name, skill, fn)
            entry["levels"].append({"name": skill, "questions": qs, "exam": False})
            total += len(qs)
        topics.append(entry)
    by_name = {t["name"]: t for t in topics}
    lessons = []
    for t in topics:
        secs = LESSONS.get(t["name"])
        if not secs:
            raise RuntimeError(f"no lesson for {t['name']}")
        known = {l["name"] for l in t["levels"]}
        built = []
        for title, notes, examples, warns, skills in secs:
            for s in skills:
                if s not in known:
                    raise RuntimeError(f"{t['name']}: lesson names a missing skill {s!r}")
            built.append({"title": title, "teach": md(notes),
                          "examples": [{"intro": f"<p>{inline(q)}</p>", "lines": [f"<p>{inline(x)}</p>" for x in steps]} for q, steps in examples],
                          "warnings": [f"<p>{inline(w)}</p>" for w in warns], "refs": [[t["id"], s] for s in skills]})
        covered = {s for sec in secs for s in sec[4]}
        if covered != known:
            raise RuntimeError(f"{t['name']}: skills not in any lesson section: {known - covered}")
        lessons.append({"id": t["id"], "title": t["name"], "unit": "Number skills" if t["gym"] else t["unit"], "worksheet": False, "sections": built})
    bank = {"course": "National 4 Applications of Mathematics", "topics": topics, "lessons": lessons, "pastPapers": {}}
    out = HERE / "site/data/bank.js"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("window.BANK = " + json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print(f"{len(topics)} topics, {sum(len(t['levels']) for t in topics)} skills, {total} questions, {len(lessons)} lessons -> {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
