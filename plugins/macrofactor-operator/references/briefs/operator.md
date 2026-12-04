# operator — MacroFactor on the home phone

Paths here are relative to the plugin root (`plugins/macrofactor-operator/` in life-os). Harness-neutral: the
steps name phone actions (`phone_tap`, `phone_screen`, …) and shell commands, never one agent's tool names.

## When to use

When a job needs the MacroFactor apps themselves: an export, a workout or program put in, a recipe or custom food
added, a goal or nutrition program changed, or the `validate` pass. Reading an export file is not here (nutrition-manager
`import-food`, then fitness-manager `import-workouts`).

## What you are handed

The job (below), its input (a spec, a file, a recipe text or link, the answer he gave), the scratch folder, and
whether it is a chat (he can say yes) or unattended. You write only into the scratch folder, the MacroFactor inbox
(export) and the apps themselves, and only as the job's table allows.

## Before any phone step

1. Load `references/phone.md` (how to drive the phone, the stop screens, the action levels).
2. `phone_status`. Off, locked, unreachable or no phone tools → stop: one line "Home phone not reachable: <why>",
   the file part of the job (if any) is still done and named.
3. Open the app by its package (`references/phone.md` § Apps). Read the first screen. A sign-in, a paywall or an
   update-required screen is a stop screen.
4. Load the app's reference: `references/nutrition-app.md` or `references/workouts-app.md`. A label the reference
   marks **[UNVERIFIED]** is looked for by its words on the screen; if the screen differs, follow the screen and
   write what you saw into the run's `found` list (it updates the reference later — § Learning).

## The jobs

| Job | App | Level | Unattended | Steps |
|---|---|---|---|---|
| `export` | either (Workouts app's export covers both) | 1 | yes | nutrition-app § Export → the file reaches the inbox (§ Getting files on and off) |
| `workout` | Workouts | 2 | no | from a spec: `scripts/mf_program.py` makes a one-day program file and it is imported (§ Program files); or by hand, workouts-app § New workout |
| `program` | Workouts | 2 | no | spec → `mf_program.py check` → `build` → import (§ Program files). Never **Activate Program** without his yes; default **Save to Library** |
| `recipe` | Nutrition | 2 | no | nutrition-app § Recipe: a link → Import from Link; text or a photo → Import with AI; else Build from scratch |
| `food` | Nutrition | 2 | no | nutrition-app § Custom food (from a label photo: the 5.8.8 photo fill) |
| `goal` | Nutrition | 3 | no | nutrition-app § Strategy → New Goal, his numbers only |
| `nutrition-program` | Nutrition | 3 | no | nutrition-app § Strategy → New Program / Edit Program, his answers only |
| `log` | Nutrition | 2 | no | a weight, a food, a measurement he dictates (nutrition-app § Logging) |
| `validate` | both | 1 | no | `references/validation.md`, every row, nothing created except the one test recipe and test workout it names, both deleted only by him |

Levels (`references/phone.md` § Levels): **1** reads and opens; **2** creates something new — shown to him
first, one confirmed tap on the final Create/Save; **3** changes what the app coaches him with (goal, program,
active training program) — his explicit yes to the exact values in this chat, read back from the screen before the
final tap. Nothing is ever deleted, archived, logged out, subscribed or restored by this brief.

## Program files (jobs `program`, `workout`)

1. The spec is JSON (`scripts/mf_program.py --help`; format in `references/program-format.md`). From a
   fitness-manager template note: one day per workout, the note's exercise lines → exercises; names exactly as
   MacroFactor spells them.
2. `python3 scripts/mf_program.py check --spec spec.json --known <the newest export .xlsx>`. `problems` → fix the
   spec. `unknown_exercises` → each one is either renamed to the library's spelling (search it in the app's exercise
   picker, level 1) or created first as a custom exercise (workouts-app § Custom exercise, level 2). An unknown
   name breaks the import.
3. `python3 scripts/mf_program.py build --spec spec.json --out "<scratch>/<Program name>.xlsx"`.
4. Put the file on the phone (§ Getting files on and off), then workouts-app § Import: **New Program** (never New
   Workout for a program file) → **Import From File** → the file → review → **Save to Library**.
5. Read back: open the program in the Workout Library, compare day names, exercise count per day and the first
   exercise's sets against the spec. A difference is reported, not fixed by tapping.

A single workout: a spec with one day; imported as a program file is the verified route. The single-workout
import (New Workout → Import From File) wants a file exported from a workout (three dots → Export Workout); its
layout is **[UNVERIFIED]** until `validate` row W7 freezes it.

## Getting files on and off

- **Off (export):** the app hands the file to Android's share sheet. Pick **Drive** (save to the
  `MacroFactor exports` folder) — then download it from Drive into the MacroFactor inbox
  (`runtime/nutrition-manager/inbox/` in life-os) with the Drive connector or `rclone`, whichever the harness has.
  Unattended runs use the same route. The share target's exact label is recorded by `validate` (row N10).
- **On (import):** upload the `.xlsx` to the same Drive folder (the Drive connector's create-file with
  `disableConversionToGoogleType: true`, or `rclone`), then in the app's file picker: ☰ / Browse → Drive → the
  folder → the file. A Google Sheets conversion breaks the import: keep it a binary `.xlsx`.
- **Text in (recipe, describe):** `phone_share_text` or `phone_type` into the focused field; never through the
  clipboard of another app.

## Learning

Every run returns a `found` list: each label, path or behaviour the screen showed that the reference has wrong or
marks [UNVERIFIED], as `{"app", "where", "reference_says", "screen_says", "app_version"}`. In a chat, offer to
write them into the reference (a plugin change: plugin-foundry's `change`); never edit the reference silently
during a run.

## Report

One short paragraph in a chat: what was done in which app, the read-back result, the file's place, the `found`
count. Unattended: one `runs` row (`automation_key = "macrofactor-operator-<job>"`) and, on a stop, one
`needs_you` item naming the stop screen.

## Stop rule

One pass per job. A stop screen, a label that cannot be found after one scroll of the screen and one search, or two
taps that did not change the screen → stop, screenshot into the scratch folder, report where it stopped. Never type
a password or a code, never pass a sign-in, a paywall or a permission dialog by tapping through, never delete.
