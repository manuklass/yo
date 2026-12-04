# MacroFactor (nutrition) — the operating manual

Researched 4 Dec 2026 from the official help center (`help.macrofactorapp.com/en/articles/<id>`, cited as
"art. N"), release notes (macrofactor.com, latest seen 5.8.8, 11 Sep 2026) and a real all-time export.
Help articles trail the app by a version or two: **[UNVERIFIED]** marks a label not yet seen on the phone. The
`validate` pass (`references/validation.md`) turns marks into facts; record the app version with each fix.

## Navigation

- Bottom bar: **Dashboard · Food Log · (+) · Strategy · More** — "More" bottom-right (art. 68), "+" bottom-middle
  (art. 112), "Strategy" in the bottom menu (art. 90). Order [UNVERIFIED].
- **(+)** opens the **Shortcuts** sheet: Search, Scan, Quick Add, Library, Describe, AI, **New Food**, **New
  Recipe**, weight, … Its settings icon (top right) or More → Feature Settings → Shortcuts → "Add or Remove
  Shortcuts" turns items on; drag the two-line handle to reorder (art. 112, 258).
- Toolbar on Dashboard / Food Log / Strategy: set via Shortcuts → Customize Toolbar.
- Food Log page: calendar week banner; top-right calendar, customization (middle) and ⋮; top-left menu holds
  **copy day** (art. 45, 95, 218).
- More: Feature Settings (Food Log, Shortcuts, Integrations, …), **Data Management** (Data Export),
  Subscription, account.
- Android: long-press the app icon for food search / barcode shortcuts; home-screen widgets (art. 212, 213).

## Logging (job `log`)

The Food Log is an **hourly timeline** — no breakfast/lunch/dinner slots; the hour is the slot. Foods are staged
on a **Plate**, then committed with **Log Foods** (art. 218, 215).

- Logging screen ribbon: **Scan · Search · Quick Add · Library · Describe · AI**.
- **Search** (art. 215): results grouped From History / Custom / Common / Branded. Tap a result → set unit and
  quantity → **Add** (to plate) or **Log Foods** (log the plate). The small "+" on a tile adds it at once.
- **Quick Add** (art. 41): Energy, Protein, Fat, Carbs, Alcohol, optional name → Quick Add / Log Foods. Not saved
  for later searches.
- **Describe** (art. 216): type the meal → **Find Foods** → review plate → Log Foods. The agent's best route for a
  dictated meal.
- **AI** (art. 258; 5.5.7): modes **Snap** and **Describe** [UNVERIFIED labels]; photos, text, menu photos.
  Result lands on the plate; recipe results expand with **Expand Ingredients**.
- Date and time: the plate's calendar icon → pick → **Log to Date and Time**; or the "+" beside an hour on the
  timeline.
- Edit: tap the tile → **Edit** (art. 98). Move: tile → move → target hour (art. 97). Copy/paste: tile(s) → Copy →
  To Now / To Today / To Tomorrow / Paste Inline / Multi-paste Inline / Date & Time / To Dates (art. 95).
  Delete is never done here.
- **Weight** (art. 15): (+) → weight → date, weight, optional body fat % → ✓. Or Dashboard → Scale Weight tile →
  "+" (top right).
- **Body measurements** (art. 120): Dashboard → Body Metrics → See All → Full Body → "+" → values → ✓.
- **Steps** (art. 255): Dashboard → Steps → "+" → date, count → Save.

## Custom food (job `food`)

art. 5: (+) → **New Food** (also Library "+", a failed barcode scan, "To Custom").
1. General: icon, Food name, Brand, Barcode (Scan Barcode / Enter barcode manually) → **Next**.
2. Serving basis: **Serving / 100g / 100ml**. Per serving: weight (recommended), quantity, serving name → **Next**.
3. Nutrition: entry order **US Labels / Non-US Labels / Food Detail View**; kJ/kcal, sodium/salt toggles.
4. **Create** (level 2) or **Create & Add**.

5.8.8: photograph front and back of the pack to fill the food [UNVERIFIED label].

## Recipe (job `recipe`)

art. 6: (+) → **New Recipe** → first screen: **Build from scratch · Import from Link · Import with AI** → **Next**.

- **Import from Link** (art. 259, since ~5.2.2): paste URL → **Import** → name, servings, ingredients, method
  filled → review, optional Total Weight → **Next** → steps → **Create**.
- **Import with AI** (art. 398, Apr 2026): photo (camera/gallery) and/or **text** → **Analyze** → review →
  **Create**. Pasting the recipe text (`phone_share_text`) is the agent's easiest route for a recipe from the vault
  or a reel.
- **Build from scratch**: name, **Serving Quantity** → **Add Ingredients** (the normal search/scan flow, each
  ingredient's quantity set) → optional steps, notes → optional **Total Weight (g)** (cooked weight; the raw sum
  shows in grey) → **Create**.
- Batch to log by weight: servings 1.0 + Total Weight. Equal portions: servings = portions (art. 223). For his
  pot meals: servings = the portions the pot gives, Total Weight = the cooked pot.
- Read back: Library → Recipes → the recipe → the per-serving kcal and protein against what was shown to him.
- Edit (art. 9): Library → Recipes → recipe → Edit → **Edit** / Edit & Add; applies going forward only (art. 240).
- From logged foods (art. 14): select the hour's foods → bottom bar → **Create recipe**.
- Share (art. 114): recipe → **Share** → system share sheet or link.
- A saved "meal" is a recipe; there is no other meal object (art. 239).

Names: match the vault's recipe title exactly — nutrition-manager's `import-food` and health-sync key on the name.

## Strategy (jobs `goal`, `nutrition-program`) — level 3

Strategy tab: a horizontal button row under the header (scroll it): **New Goal · New Program · Edit Program ·
Edit Goal · Change Check-in Day** (right end) (art. 90, 242, 124).

- **New Goal** (art. 90): lose / maintain / gain → target weight + rate slider (green zone) → review → **done**.
  Coached and collaborative programs take the goal at the next check-in unless a new program is made now.
- **Program styles** (art. 91): **Coached** (algorithm sets all, weekly; calorie floor), **Collaborative**
  (weekly budget set by MacroFactor, he sets the per-day split), **Manual** (he sets everything; no adjustment).
  Switching loses no data.
- **New Program** (art. 242): Set Program Preferences → style → questions (diet presets Balanced, High-Carb/Low-Fat,
  Low-Carb/High-Fat, Keto, Vegetarian/Vegan, IF) → review → **Done**.
- **Edit Program** (art. 243): protein target, carb/fat split, **calorie shifting** (move calories to chosen days,
  e.g. training days) → **done**.
- Per-day targets: Collaborative or Manual (art. 30); the editor's screen is [UNVERIFIED].
- Check-in day: row → Change Check-in Day → day → ✓.
- "Phases" are goals: a diet break = maintain for 1–2 weeks then back; refeeds = per-day targets or shifting.
- After any change the next export's *Nutrition Program Settings* sheet carries it (7 rows per update); that is
  how `import-food` learns the new goals — no other hand-off is needed.

## Export (job `export`) — level 1

art. 68 / 356: **More → Data Management → Data Export**. Two tabs:

- **Quick Export**: a time frame (and Nutrition / Workouts / both) → one progress spreadsheet (expenditure, trend,
  scale weight, calories, macros, targets).
- **Granular Export**: tick datasets → **Export**. "Individual spreadsheets"; a single-dataset export has been seen
  as CSV [UNVERIFIED].
- **What the importers need:** the all-time Excel file with every dataset, `MacroFactor-YYYYMMDDhhmmss.xlsx`,
  ~38 sheets (food, body, recipes, program settings **and** the workout sheets). Which tab and ticks produce
  exactly that file is recorded by `validate` row N9 — until then: Granular, every dataset ticked, All time.
- The file goes to Android's share sheet → Drive (operator brief § Getting files on and off).
- No per-entry food log exists in the known export (daily totals only); a "Food Log" dataset in Granular is
  [UNVERIFIED].

## Imports into the app

None from files: no MyFitnessPal / Cronometer / CSV import. Inbound data is Health Connect only (More →
Integrations → Health Connect; weight, body fat, nutrition totals, steps in; weight and nutrition out; priority
Manual > Food Log > Health Connect) (art. 102, 255, 56). Recipes come in by link, AI or by hand.

## No API

No public API (developer, r/MacroFactor 2023); the unofficial Firestore client is archived. Android has no
Shortcuts/Tasker hook. The phone and the export are the only channels.
