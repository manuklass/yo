# The program file — what MacroFactor Workouts imports

Frozen 4 Dec 2026 from a real all-time export (the *Training Programs* sheet, Oct 2026; fitness-manager's
`plugins/fitness-manager/references/import-formats.md` § MacroFactor — workouts reads the same sheet) and the public spec
github.com/seanfreiburg/macrofactor-workout-format (Android 1.4.5). `scripts/mf_program.py` writes and reads it;
`scripts/test_mf_program.py` pins it, and round-trips the real export when fitness-manager's fixture is present.

## Layout — one sheet, `Training Programs`

| Row | Cells |
|---|---|
| 1 | `Program: <name>` · `Cycles: <n>` · `Deload: None\|First Cycle\|Last Cycle` · `Color: <colour>` · `Icon: <icon>` |
| 2 | `Block 1` |
| per cycle | header: `Cycle <n>` · `Exercise` · `Skipped` · `Notes` · then per set k: `Set k Type` · `Set k Rep Range` · `Set k RIR` · `Set k Rest` |
| per day | first exercise row: A = `<Day> @ <Gym>`; B = exercise; C = `No`/`Yes`; D = note; then the sets. Further exercises: A empty. A rest day: A = `Rest`, nothing else. |

Values:

- Set type: `Standard Set`, `Warm-Up Set`, `Drop Set`, `Myo Set`, `Failure Set`.
- Rep range: `8 - 12` (spaces around the dash); a fixed number is `5 - 5`. Drop set: `6 - 6 (4 - 4)`, RIR `1 (2)`;
  two drops `… (…, …)`, RIR `0 (0, 0)`.
- RIR: a whole number (a string only for drops). Rest: whole seconds, or empty for the default timer.
- Superset: the member's name ends ` ∈ SS<n>`, the members adjacent, at least two.
- **Every cycle repeats the same days and exercises** — the importer rejects a file whose cycles differ.
- A full export may hold several programs one after the other (a blank row between); an import file holds one.
- Exercise names: exactly the library's or the account's custom exercises; header names in other sheets of an
  export can hold a doubled space — `mf_program.py names` collapses it.
- Exported files carry the account's name in the file properties: never commit one to a public place.

## Spec → file

```
python3 scripts/mf_program.py check --spec spec.json --known <newest export.xlsx>
python3 scripts/mf_program.py build --spec spec.json --out "<Program>.xlsx"
python3 scripts/mf_program.py read  --xlsx <export.xlsx> --program "<name>" --out spec.json   # start from an existing one
```

Colour and icon names seen: `Green`, `Orange`; `Arrow Shape Up Stack`, `Chess Queen`. Others are
whatever the app's picker shows ([UNVERIFIED] list) — a wrong name is a `validate` row W8 question.
