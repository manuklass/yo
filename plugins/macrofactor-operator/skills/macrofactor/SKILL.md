---
name: macrofactor
description: Operates the MacroFactor and MacroFactor Workouts apps on the home phone — exports the data, builds or imports a workout or program, adds a recipe or custom food, changes a goal or nutrition program. Use when he says export MacroFactor, add this workout, import this program, add this recipe to MacroFactor. Reading the export is import-food's.
argument-hint: "export | workout <name|spec.json> | program <spec.json|.xlsx> | recipe <text|link> | food <label> | goal | nutrition-program | validate"
---

# MacroFactor — operating the two apps

Thin adapter. The procedure is harness-neutral and lives in the plugin's references, so any agent
(Claude Code, Codex, the life-os runner) follows the same steps:

1. Read `references/briefs/operator.md` and follow it. It names the reference to load for each job:
   `references/nutrition-app.md`, `references/workouts-app.md`, `references/program-format.md`,
   `references/phone.md`, `references/validation.md`.
2. The phone tools are the home-phone MCP server's (`phone_status`, `phone_open`, `phone_screen`,
   `phone_screenshot`, `phone_tap`, `phone_type`, `phone_scroll`, `phone_key`, `phone_share_text`). In Claude
   Code they are `mcp__home-phone__*`: load their schemas with ToolSearch `+home-phone` before the first call. No
   such tools in this session → the phone part stops at once with one line (the brief's stop rule); the file
   work (`scripts/mf_program.py`) still runs.
3. **In an interactive chat with many screens to read** (an export, a whole program built by hand, `validate`),
   start a fresh sub-session for the phone part: its prompt the five lines of AGENTS.md § 10, then "Read
   `plugins/macrofactor-operator/references/briefs/operator.md` and follow it", then the job and the scratch
   folder. Never paste the brief in. A short job (one recipe, one export) runs in this context.
4. **Scheduled run:** follow the brief directly in one pass; only the jobs it marks `unattended: yes`.

Reading the exported file is not this skill's: hand the `.xlsx` to nutrition-manager's `import-food`
(food, recipes, targets), which then calls fitness-manager's `import-workouts`. A workout planned by
fitness-manager's `plan-training` is put into the app here (job `workout`).

## Stop rule

The brief's: one confirmation per acting step, nothing deleted, no sign-in typed, a stop screen ends the
phone part.
