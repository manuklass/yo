#!/usr/bin/env python3
"""MacroFactor Workouts program files: JSON spec <-> importable .xlsx.

The format is the *Training Programs* sheet MacroFactor Workouts exports (Program Settings >
Export Program) and imports (+ > New Program > Import From File). Frozen from a real export
(Oct 2026) and the public reverse-engineered spec (github.com/seanfreiburg/macrofactor-workout-format).
See ../references/program-format.md.

Commands
  build   --spec program.json --out Program.xlsx              JSON spec -> one-program .xlsx
  read    --xlsx Export.xlsx [--program NAME] [--out p.json]  exported sheet -> JSON spec(s)
  check   --spec program.json [--known names.txt|Export.xlsx] validate; unknown exercise names listed
  names   --xlsx Export.xlsx [--out names.txt]                exercise names the account is known to have

Spec (JSON)
{
  "name": "Upper/Lower 4d", "cycles": 7, "deload": "None",          # None | First Cycle | Last Cycle
  "color": "Green", "icon": "Arrow Shape Up Stack", "gym": "My Gym",
  "days": [
    {"name": "Upper A", "exercises": [
        {"name": "Barbell Bench Press", "sets": 3, "reps": "6-8", "rir": 1, "rest": 180,
         "notes": "pause on chest"},
        {"name": "Cable Lateral Raise", "superset": 1,
         "sets": [{"type": "Standard Set", "reps": "12-15", "rir": 0},
                  {"type": "Drop Set", "reps": "12 - 15 (8 - 10)", "rir": "0 (0)"}]},
        {"name": "Cable Rope Face Pull", "superset": 1, "sets": 2, "reps": "15-20", "rir": 1}
    ]},
    {"rest": true}
  ]
}
Exit codes: 0 ok, 1 usage, 2 format problem (the message names it).
"""
import argparse
import json
import re
import sys

try:
    import openpyxl
except ImportError:  # pragma: no cover
    sys.exit("needs openpyxl: python3 -m pip install --user openpyxl")

SHEET = "Training Programs"
SET_TYPES = {"Standard Set", "Warm-Up Set", "Drop Set", "Myo Set", "Failure Set"}
DELOADS = {"None", "First Cycle", "Last Cycle"}
SS_RE = re.compile(r"\s*∈\s*SS(\d+)\s*$")


def fail(msg):
    print(f"MacroFactor program format: {msg}", file=sys.stderr)
    sys.exit(2)


def norm_reps(r):
    """'8-12' -> '8 - 12'; '10' -> '10 - 10'; drop-set strings keep their parentheses."""
    if r is None:
        return None
    s = re.sub(r"\s*-\s*", " - ", str(r).strip())
    if re.fullmatch(r"\d+", s):
        s = f"{s} - {s}"
    return s


def expand_sets(ex):
    sets = ex.get("sets")
    if isinstance(sets, bool):
        sets = None
    if isinstance(sets, int):
        return [{"type": ex.get("type", "Standard Set"), "reps": ex.get("reps"),
                 "rir": ex.get("rir"), "rest": ex.get("rest")} for _ in range(sets)]
    if isinstance(sets, list):
        return [{"type": s.get("type", "Standard Set"), "reps": s.get("reps", ex.get("reps")),
                 "rir": s.get("rir", ex.get("rir")), "rest": s.get("rest", ex.get("rest"))}
                for s in sets]
    return None


def validate(spec, known=None):
    """-> (problems, unknown exercise names). `known` is a set of lower-case names or None."""
    problems, unknown = [], []
    if not spec.get("name"):
        problems.append("program has no name")
    cycles = spec.get("cycles", 7)
    if not isinstance(cycles, int) or isinstance(cycles, bool) or not 1 <= cycles <= 52:
        problems.append("cycles must be a whole number 1-52")
    if spec.get("deload", "None") not in DELOADS:
        problems.append(f"deload must be one of {sorted(DELOADS)}")
    days = spec.get("days") or []
    if not days:
        problems.append("no days")
    if len(days) > 14:
        problems.append("more than 14 days in a cycle")
    for d in days:
        if d.get("rest"):
            continue
        dn = d.get("name")
        if not dn:
            problems.append("a training day has no name")
        if "@" in str(dn or ""):
            problems.append(f"day {dn!r}: put the gym in 'gym', not in the name")
        if not d.get("exercises"):
            problems.append(f"day {dn!r} has no exercises (a rest day is {{\"rest\": true}})")
        ss_count = {}
        for ex in d.get("exercises") or []:
            n = (ex.get("name") or "").strip()
            if not n:
                problems.append(f"day {dn!r}: an exercise has no name")
                continue
            if SS_RE.search(n):
                problems.append(f"{n!r}: put the superset number in 'superset', not in the name")
            if known is not None and n.lower() not in known:
                unknown.append(n)
            if ex.get("superset") is not None:
                ss_count[ex["superset"]] = ss_count.get(ex["superset"], 0) + 1
            sets = expand_sets(ex)
            if not sets:
                problems.append(f"{n}: 'sets' must be a number >= 1 or a list of sets")
                continue
            for i, s in enumerate(sets, 1):
                if s["type"] not in SET_TYPES:
                    problems.append(f"{n} set {i}: type {s['type']!r} not in {sorted(SET_TYPES)}")
                if not s["reps"]:
                    problems.append(f"{n} set {i}: no rep range")
                if s["rest"] is not None and (not isinstance(s["rest"], int) or isinstance(s["rest"], bool)):
                    problems.append(f"{n} set {i}: rest is whole seconds")
        for k, c in ss_count.items():
            if c < 2:
                problems.append(f"day {dn!r}: superset {k} has only one exercise")
    return problems, sorted(set(unknown))


def build(spec, out):
    problems, _ = validate(spec)
    if problems:
        fail("; ".join(problems))
    days, cycles, gym = spec["days"], spec.get("cycles", 7), spec.get("gym")
    max_sets = max((len(expand_sets(e)) for d in days if not d.get("rest") for e in d["exercises"]),
                   default=1)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = SHEET
    ws.append([f"Program: {spec['name']}", f"Cycles: {cycles}", f"Deload: {spec.get('deload', 'None')}",
               f"Color: {spec.get('color', 'Green')}", f"Icon: {spec.get('icon', 'Arrow Shape Up Stack')}"])
    ws.append(["Block 1"])
    for c in range(1, cycles + 1):      # every cycle repeats the same days: the importer requires it
        hdr = [f"Cycle {c}", "Exercise", "Skipped", "Notes"]
        for k in range(1, max_sets + 1):
            hdr += [f"Set {k} Type", f"Set {k} Rep Range", f"Set {k} RIR", f"Set {k} Rest"]
        ws.append(hdr)
        for d in days:
            if d.get("rest"):
                ws.append(["Rest"])
                continue
            g = d.get("gym", gym)
            label = f"{d['name']} @ {g}" if g else d["name"]
            for i, ex in enumerate(d["exercises"]):
                name = ex["name"].strip()
                if ex.get("superset") is not None:
                    name = f"{name} ∈ SS{ex['superset']}"
                row = [label if i == 0 else None, name, "Yes" if ex.get("skipped") else "No", ex.get("notes")]
                for s in expand_sets(ex):
                    rir = s["rir"]
                    row += [s["type"], norm_reps(s["reps"]),
                            rir if rir is None or isinstance(rir, int) else str(rir), s["rest"]]
                ws.append(row)
    wb.save(out)
    return {"file": out, "program": spec["name"], "days": len(days), "cycles": cycles, "max_sets": max_sets}


def read(path, only=None):
    wb = openpyxl.load_workbook(path, read_only=True)
    if SHEET not in wb.sheetnames:
        fail(f"no sheet {SHEET!r} in {path}")
    progs, cur, cycle, day = [], None, 0, None
    for r in wb[SHEET].iter_rows(values_only=True):
        a = r[0] if r else None
        if isinstance(a, str) and a.startswith("Program: "):
            meta = {}
            for cell in r:
                if isinstance(cell, str) and ": " in cell:
                    k, v = cell.split(": ", 1)
                    meta[k.lower()] = v
            cur = {"name": meta.get("program"), "cycles": int(meta.get("cycles", 7)),
                   "deload": meta.get("deload", "None"), "color": meta.get("color"),
                   "icon": meta.get("icon"), "days": []}
            progs.append(cur)
            cycle, day = 0, None
            continue
        if cur is None or a == "Block 1" or (a is None and (len(r) < 2 or r[1] is None)):
            continue
        if isinstance(a, str) and re.fullmatch(r"Cycle \d+", a):
            cycle += 1
            continue
        if cycle != 1:  # the cycles repeat; the first one is the template
            continue
        if a == "Rest":
            cur["days"].append({"rest": True})
            day = None
            continue
        if a is not None:
            name, _, g = str(a).partition(" @ ")
            day = {"name": name, "exercises": []}
            if g:
                day["gym"] = g
                cur.setdefault("gym", g)
            cur["days"].append(day)
        if day is None:
            fail(f"an exercise row before any day: {r[1]!r}")
        exname = str(r[1])
        m = SS_RE.search(exname)
        ex = {"name": SS_RE.sub("", exname).strip(), "superset": int(m.group(1)) if m else None,
              "notes": r[3] if len(r) > 3 else None, "sets": []}
        if len(r) > 2 and r[2] == "Yes":
            ex["skipped"] = True
        for k in range(4, len(r), 4):
            if r[k] is None:
                continue
            ex["sets"].append({"type": r[k], "reps": r[k + 1] if k + 1 < len(r) else None,
                               "rir": r[k + 2] if k + 2 < len(r) else None,
                               "rest": r[k + 3] if k + 3 < len(r) else None})
        day["exercises"].append(ex)
    for p in progs:     # a day's gym equal to the program's gym is implied
        for d in p["days"]:
            if d.get("gym") == p.get("gym"):
                d.pop("gym", None)
    if only:
        progs = [p for p in progs if p["name"] == only]
        if not progs:
            fail(f"no program named {only!r}")
    return progs


def known_names(path):
    """Exercise names from a full export: exercise-sheet headers, programs, custom exercises."""
    names = set()
    wb = openpyxl.load_workbook(path, read_only=True)
    for sh in wb.sheetnames:
        ws = wb[sh]
        if sh.startswith("Exercises - "):
            for row in ws.iter_rows(max_row=1, values_only=True):
                for h in row[1:]:
                    if h:
                        names.add(re.sub(r"\s*\([^()]*\)\s*$", "", re.sub(r"\s+", " ", str(h))).strip())
        elif sh == "Custom Exercises":
            for row in ws.iter_rows(min_row=2, values_only=True):
                if row and row[0]:
                    names.add(str(row[0]).strip())
    if SHEET in wb.sheetnames:
        for p in read(path):
            for d in p["days"]:
                for e in d.get("exercises", []):
                    names.add(e["name"])
    return sorted(n for n in names if n)


def load_known(arg):
    if arg is None:
        return None
    if arg.endswith(".xlsx"):
        return {n.lower() for n in known_names(arg)}
    with open(arg, encoding="utf-8") as f:
        return {line.strip().lower() for line in f if line.strip()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--spec", required=True); b.add_argument("--out", required=True)
    r = sub.add_parser("read"); r.add_argument("--xlsx", required=True); r.add_argument("--program"); r.add_argument("--out")
    c = sub.add_parser("check"); c.add_argument("--spec", required=True); c.add_argument("--known")
    n = sub.add_parser("names"); n.add_argument("--xlsx", required=True); n.add_argument("--out")
    a = ap.parse_args(argv)
    if a.cmd == "build":
        with open(a.spec, encoding="utf-8") as f:
            print(json.dumps(build(json.load(f), a.out), ensure_ascii=False))
    elif a.cmd == "read":
        progs = read(a.xlsx, a.program)
        out = json.dumps(progs[0] if a.program else progs, ensure_ascii=False, indent=1, default=str)
        if a.out:
            with open(a.out, "w", encoding="utf-8") as f:
                f.write(out)
            print(json.dumps({"programs": [p["name"] for p in progs], "out": a.out}, ensure_ascii=False))
        else:
            print(out)
    elif a.cmd == "check":
        with open(a.spec, encoding="utf-8") as f:
            problems, unknown = validate(json.load(f), load_known(a.known))
        print(json.dumps({"problems": problems, "unknown_exercises": unknown}, ensure_ascii=False, indent=1))
        sys.exit(2 if problems else 0)
    elif a.cmd == "names":
        names = known_names(a.xlsx)
        if a.out:
            with open(a.out, "w", encoding="utf-8") as f:
                f.write("\n".join(names) + "\n")
            print(json.dumps({"names": len(names), "out": a.out}))
        else:
            print("\n".join(names))


if __name__ == "__main__":
    main()
