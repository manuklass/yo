# MacroFactor Workouts — the operating manual

Researched 4 Dec 2026 from the help center collection "MacroFactor Workouts"
(`help.macrofactorapp.com/en/articles/<id>`, cited "HC N"), release notes (macrofactor.com, 1.5.0 of 3 Dec 2026
the latest) and a real export. **[UNVERIFIED]** = not yet seen on the phone (`references/validation.md`).

## The app

- Separate app: **MacroFactor Workouts**, package `com.sbs.train`, launched 12 Jan 2026. Same account as the
  nutrition app (same email, same sign-in method). Shared between the apps: body weight, circumference
  measurements, period data, photos, some habits. Neither app adjusts from the other's training data (HC 381).
- Health: More → General → Integrations → Health Connect (HC 354). What it writes on Android is [UNVERIFIED].

## Navigation

- Bottom bar: **Dashboard · Workout · (+) · ? · More** — the 4th tab [UNVERIFIED].
- **(+)** Shortcuts: Weight, Metrics, Photos, History, **New program**, **New workout** (HC 365).
- **Workout tab:** the active program block (collapsible), **Workout Library** (Expand), a **More** section with
  **Empty Workout**; top-right **+** = Create menu (New Section / New Program / New Workout, HC 404); top-right ⋮ =
  **Workout History** (HC 289, 308, 339).
- **More → Feature Settings:** Dashboard, Workouts (rest timers, warm-ups, Smart Progression, training density),
  Shortcuts, **Exercises** (library + custom), **Gym Profiles** (HC 352). **More → Data Management → Data Export**.

## Programs

**Smart Generation** (HC 285): + → **New Program** → Next → **Use Smart Generation** → goal, focus points (5),
deprioritised muscles, days/week, minutes/session (per workout since 1.5.0), gym profile, split (21), deloads,
experience, name/icon/colour → review → **Save to Library** or **Activate Program** (level 3).

**Build from Scratch** (HC 286): + → New Program → Next → **Build from Scratch** → name/icon/colour → a day →
**Add Exercises** (search, filters; "+" per exercise; bag icon shows the count) → tap the rectangle under an
exercise for sets / rep range / RIR / rest → tap a set number for its type → **Add Day +**; an empty day = rest →
default 7 cycles → **Save to Library**.

**Editing** (program → settings icon, top right): Cycles 1–52 (+/−, X saves, HC 302); **Day Order → Edit**
(≤14 days, HC 301); Periodization (HC 388); Deload First/Last Cycle (HC 297); **Export Program** (HC 287).
Reorder exercises: **Reorder** → drag → Done (HC 296). Exercise ⋮: Swap, Superset, Remove from workout. RIR per
set: tap the middle of the active program → tap the RIR → Save / Save To All Cycles / More Options (HC 293).

**Activate / switch:** Workout Library → Expand → drag the program into the active area, or Activate Program at
creation (level 3; history is kept, HC 289).

**Progression:** More → Feature Settings → Workout → **Smart Progression** (Apply in session, Initial log fill,
Expand Rep Range, Weight Match) (HC 305). During a session the **Update Program** toggle decides whether edits
go back to the program; "Update Workout Plan" after a changed session is level 3 (HC 395).

## New workout (job `workout`, by hand)

HC 307: (+) → **New workout** → Next → **Build from scratch** → Next → name, gym profile → "+" by "0 Exercises" →
**Add Exercises** → "+" on each → **Done** → per exercise ⋮ for superset, targets → **Save to Library**.

Empty workout (HC 308): Workout tab → More → **Empty Workout** → "+" → Add Exercises → Done → **Save Workout
Plan** (or Start Workout).

Set types: tap the set number → Standard / Warm-up (W) / Drop (D) / Myo (M) / Failure (F) (HC 317). Supersets:
⋮ → **Superset** → previous/next (make them adjacent first); undo with Detach from superset (HC 321). Rest timers:
More → Feature Settings → Workouts → Rest Timer (HC 303). Warm-ups: Smart Warm-Up (HC 304). Notes: action bar →
Note → Session / Exercise / Program (HC 323).

A fitness-manager `plan-training` draft is entered with its **exact name** — health-sync links his sessions to the
template by that name.

## Custom exercise (level 2)

HC 328: More → Feature Settings → **Exercises** → "+" (top right), or the exercise picker's "+" (top left) → name,
metric → type (compound upper / compound lower / isolation upper / isolation lower / core) → laterality → muscles
(tap once P, twice S) → equipment or **Bodyweight Exercise** → optional fields → **Create Exercise**.

## Import (jobs `program`, `workout`) — level 2

Programs and single workouts only, `.xlsx` only; **no history import** from Strong, Hevy or CSV (HC 287, 384).

- **Program:** + → **New Program** (not New Workout) → **Import From File** → pick the file → confirm → **Save to
  Library** (or Activate Program, level 3).
- **Workout:** + → **New Workout** → **Import From File** ("Import Workout From File", HC 402) → confirm → Save to
  Library.
- Rules: no template download — an exported file is the template; headers unchanged; exercise names exactly the
  library's or the account's custom exercises (an unknown custom exercise breaks it); every cycle repeats the same
  days. File layout: `references/program-format.md`; made by `scripts/mf_program.py`.

## Logging a session (read-mostly here)

Start: Workout tab → the workout → **Start Workout** (HC 309). Set rows: previous | weight | reps → ✓ (HC 310).
☰ (top left): Pause, Minimize, **Complete workout**, Workout settings, Gym settings, Discard (never). Swap: the
exercise → **Swap** → Swap Exercise / Find Other Replacements (HC 332). Past workouts: ⋮ → Workout History →
workout → Edit (HC 340). This plugin logs a past session only on his dictation (level 2) and never discards one.

## Export (job `export`) — level 1

- One program: program → settings → scroll → **Export Program**; one workout: ⋮ → **Export Workout** → save icon
  or share (HC 287, 402).
- Everything: **More → Data Management → Data Export** (HC 356). **Quick Export** (time frame; Workouts,
  Nutrition or both → one summary spreadsheet) or **Granular Export** (datasets: Exercises, Muscle groups, Gym
  profiles, …, plus optional nutrition and weight → **Export**).
- The known all-time file has no per-set log; third parties describe a Granular **Workout Log** dataset with
  per-set rows [UNVERIFIED] — `validate` row W9 checks it. If it exists, fitness-manager's `import-workouts` would
  want it (a plugin change, not this one's).

## Gyms, library, analytics

Gym profiles: More → Feature Settings → Gym Profiles → **Add New Gym Profile** (HC 300); the default is the top
one (long-press drag). Library ~1,200 exercises (1.5.0). Dashboard → Workouts; Muscle Groups → See All (HC 343).

## No API

None; the phone, the `.xlsx` program files and the Data Export are the channels.
