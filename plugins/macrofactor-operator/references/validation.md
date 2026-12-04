# validate — checking the manuals on the real phone

Run once after install, and again when an app update changes a screen. A chat only (it creates one test recipe and
one test program). Each row: do it, read the screen, write `ok` or what the screen said into
`<scratch>/validation.json` as `{"row", "result": "ok|differs|blocked", "screen_says", "app_version", "screenshot"}`.
At the end, every `differs` becomes a proposed edit to the named reference (operator brief § Learning), and the
[UNVERIFIED] marks that came back `ok` are proposed for removal.

## Phone

| Row | Check |
|---|---|
| P1 | `phone_status` answers; the phone is unlocked and charging. |
| P2 | Both apps installed (`phone_open` each package); both signed in to his account (no sign-in screen). Record each app's version (More → about / version line). A sign-in screen → stop: he signs in himself. |
| P3 | The nutrition app's package name (`references/phone.md` § Apps marks it [UNVERIFIED]). |
| P4 | Drive is installed and signed in, and appears in the share sheet and in the file picker. |

## Nutrition app

| Row | Check | Reference |
|---|---|---|
| N1 | Bottom tab labels and order. | nutrition-app § Navigation |
| N2 | (+) Shortcuts sheet: which items show; New Food, New Recipe, Describe, AI present. | § Navigation |
| N3 | Logging style: Speed or Context (More → Feature Settings → Food Log → Optimization). Read only. | phone.md § How to move |
| N4 | Logging ribbon labels; the AI tab's mode names (Snap / Describe?). Open, do not log. | § Logging |
| N5 | New Recipe first screen: the three choices' exact words. | § Recipe |
| N6 | **Test recipe** (level 2, his yes): Import with AI, text "TEST MF-OPERATOR — 200 g cooked rice, 150 g chicken breast; 2 servings" → Analyze → read the review screen → Create. Read back per-serving kcal/protein from Library → Recipes. He deletes it afterwards. | § Recipe |
| N7 | Strategy button row: every label, scrolling right to the end. Open nothing. | § Strategy |
| N8 | Edit Program: the screens up to (not including) the final done — the calorie-shifting and per-day editor labels. Back out with `back`. | § Strategy |
| N9 | Data Export: both tabs; the Granular dataset list (every name); is there a per-entry **Food Log** dataset? Which choice gives the all-time ~38-sheet `.xlsx`? | § Export |
| N10 | Export it (All time) → the share sheet → Drive → `MacroFactor exports`. The share target's label, the file name and type. Then the file reaches the inbox and `import-food --dry-run` reads it. | operator § Getting files on and off |

## Workouts app

| Row | Check | Reference |
|---|---|---|
| W1 | Bottom tab labels (the 4th one). | workouts-app § Navigation |
| W2 | Workout tab: the Create menu (top-right +) items; ⋮ → Workout History present. | § Navigation |
| W3 | More → Feature Settings sections; Exercises search works (search one name from the export). | § Navigation |
| W4 | `mf_program.py read` the newest export → pick his active program → `build` it renamed "TEST MF-OPERATOR" with `cycles: 1`. | program-format |
| W5 | Upload it to Drive (binary, no conversion) → + → New Program → **Import From File** → Drive → the file: does the picker show it, does the import succeed? Review screen words. | § Import |
| W6 | **Save to Library** (level 2, his yes), never Activate. Read back day names and exercise counts against the spec. He deletes it afterwards. | operator § Program files |
| W7 | Export one workout (⋮ → Export Workout) → Drive → `mf_program.py read` it: is it the same layout as a program file? Freeze the single-workout layout in program-format.md. | program-format |
| W8 | The program colour and icon picker: the names listed. | program-format |
| W9 | Data Export in this app: tabs and Granular datasets; is there a per-set **Workout Log**? | § Export |
| W10 | Custom exercise screen: open and read the fields (More → Feature Settings → Exercises → +); create nothing. | § Custom exercise |

## Close

`phone_key("sleep")`. Report: rows ok / differs / blocked, the app versions, the two test items he should delete
(names), the proposed reference edits.
