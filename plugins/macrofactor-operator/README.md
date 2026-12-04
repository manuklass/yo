# macrofactor-operator

Operates the **MacroFactor** (nutrition) and **MacroFactor Workouts** apps on the home phone: the data export,
workout templates and programs (built from a JSON spec into the app's own `.xlsx` program format and imported),
recipes and custom foods, goals and nutrition programs. Neither app has an API; the phone, the export and the
program files are the channels.

Staged in this repo for life-os (`plugins/macrofactor-operator/`). The staging repo is public: no personal data,
paths or exports are kept here.

## What it does

| Piece | Kind | Does |
|---|---|---|
| `skills/macrofactor/SKILL.md` | skill (thin adapter) | Routes a job to the brief; the phone tools are the home-phone MCP server's. |
| `references/briefs/operator.md` | brief (harness-neutral) | The jobs (`export`, `workout`, `program`, `recipe`, `food`, `goal`, `nutrition-program`, `log`, `validate`), their levels, the file route on and off the phone, the stop rule. |
| `references/phone.md` | reference | Driving the phone: the tools, app packages, how to move, action levels, stop screens. |
| `references/nutrition-app.md` | reference | The nutrition app: navigation, logging, custom foods, recipes, Strategy, export. |
| `references/workouts-app.md` | reference | The Workouts app: navigation, programs, workouts, custom exercises, import, export. |
| `references/program-format.md` | reference | The *Training Programs* `.xlsx` layout the app imports and exports. |
| `references/validation.md` | checklist | The pass on the real phone that freezes every [UNVERIFIED] label. |
| `scripts/mf_program.py` | tool | `build` a program file from a JSON spec; `read` an export back to specs; `check` a spec (unknown exercise names); `names` from an export. |

Not here, on purpose: reading the export (nutrition-manager `import-food`, then fitness-manager `import-workouts`)
and planning a workout (fitness-manager `plan-training`); this plugin puts their results into the apps.

Tests: `python -m pytest` in `scripts/` — the program file built and read back, the validator's refusals, the real
export round-tripped when fitness-manager's fixture is present, the skill a thin adapter, no ID or personal path.

## Status

0.1.0 — researched from the help center and release notes (4 Dec 2026), program format frozen from a real export.
**Not yet validated on the phone**: run the `validate` job (`references/validation.md`) before any other job.
