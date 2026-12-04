"""mf_program.py: the MacroFactor Workouts program file, built and read back.

No personal export is committed here. The real-export test reads fitness-manager's trimmed fixture
when that plugin is installed next to this one (life-os `plugins/`) or in the Claude plugin cache,
and is skipped otherwise.
"""
import glob
import json
import os
import subprocess
import sys

import pytest

openpyxl = pytest.importorskip("openpyxl")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mf_program as mf  # noqa: E402

SPEC = {
    "name": "Test Upper Lower", "cycles": 3, "deload": "Last Cycle", "color": "Blue",
    "icon": "Arrow Shape Up Stack", "gym": "Home Gym",
    "days": [
        {"name": "Upper A", "exercises": [
            {"name": "Barbell Bench Press", "sets": 3, "reps": "6-8", "rir": 1, "rest": 180, "notes": "pause"},
            {"name": "Cable Lateral Raise", "superset": 1,
             "sets": [{"type": "Standard Set", "reps": "12-15", "rir": 0},
                      {"type": "Drop Set", "reps": "12 - 15 (8 - 10)", "rir": "0 (0)"}]},
            {"name": "Cable Rope Face Pull", "superset": 1, "sets": 2, "reps": "15-20", "rir": 1},
        ]},
        {"rest": True},
        {"name": "Lower A", "gym": "Other Gym", "exercises": [
            {"name": "Barbell Back Squat", "sets": 4, "reps": 5, "rir": 2, "rest": 240}]},
    ],
}


def fixture():
    pats = [os.path.join(HERE, "..", "..", "fitness-manager", "scripts", "fixtures", "macrofactor-workouts-sample.xlsx"),
            os.path.expanduser("~/.claude/plugins/**/fitness-manager/scripts/fixtures/macrofactor-workouts-sample.xlsx")]
    for p in pats:
        hits = glob.glob(p, recursive=True)
        if hits:
            return hits[0]
    return None


def test_build_writes_the_frozen_layout(tmp_path):
    out = tmp_path / "p.xlsx"
    info = mf.build(SPEC, str(out))
    assert info["max_sets"] == 4 and info["cycles"] == 3
    ws = openpyxl.load_workbook(out)["Training Programs"]
    rows = [r for r in ws.iter_rows(values_only=True)]
    assert rows[0][:5] == ("Program: Test Upper Lower", "Cycles: 3", "Deload: Last Cycle", "Color: Blue",
                           "Icon: Arrow Shape Up Stack")
    assert rows[1][0] == "Block 1"
    assert rows[2][:8] == ("Cycle 1", "Exercise", "Skipped", "Notes", "Set 1 Type", "Set 1 Rep Range",
                           "Set 1 RIR", "Set 1 Rest")
    assert rows[3][:8] == ("Upper A @ Home Gym", "Barbell Bench Press", "No", "pause", "Standard Set", "6 - 8", 1, 180)
    assert rows[4][1] == "Cable Lateral Raise ∈ SS1" and rows[4][8:11] == ("Drop Set", "12 - 15 (8 - 10)", "0 (0)")
    assert rows[6][0] == "Rest"
    assert rows[7][:6] == ("Lower A @ Other Gym", "Barbell Back Squat", "No", None, "Standard Set", "5 - 5")
    assert sum(1 for r in rows if r[0] and str(r[0]).startswith("Cycle ")) == 3


def test_round_trip(tmp_path):
    out = tmp_path / "p.xlsx"
    mf.build(SPEC, str(out))
    back = mf.read(str(out), "Test Upper Lower")[0]
    mf.build(back, str(tmp_path / "q.xlsx"))
    assert mf.read(str(tmp_path / "q.xlsx"))[0] == back
    assert back["days"][1] == {"rest": True}
    assert back["days"][2]["gym"] == "Other Gym" and "gym" not in back["days"][0]


@pytest.mark.parametrize("bad, words", [
    ({"days": SPEC["days"]}, "no name"),
    (dict(SPEC, cycles=0), "cycles"),
    (dict(SPEC, deload="Middle"), "deload"),
    (dict(SPEC, days=[{"name": "A", "exercises": [{"name": "X ∈ SS1", "sets": 1, "reps": "5"}]}]), "superset"),
    (dict(SPEC, days=[{"name": "A", "exercises": [{"name": "X", "superset": 2, "sets": 1, "reps": "5"}]}]), "only one"),
    (dict(SPEC, days=[{"name": "A", "exercises": [{"name": "X", "sets": 1, "reps": "5", "type": "Giant Set"}]}]), "type"),
    (dict(SPEC, days=[{"name": "A @ Gym", "exercises": [{"name": "X", "sets": 1, "reps": "5"}]}]), "gym"),
    (dict(SPEC, days=[{"name": "A", "exercises": [{"name": "X", "reps": "5"}]}]), "sets"),
    (dict(SPEC, days=[{"name": "A", "exercises": []}]), "no exercises"),
])
def test_validate_names_the_problem(bad, words):
    problems, _ = mf.validate(bad)
    assert any(words in p for p in problems), problems


def test_check_lists_unknown_names():
    _, unknown = mf.validate(SPEC, {"barbell bench press", "barbell back squat"})
    assert unknown == ["Cable Lateral Raise", "Cable Rope Face Pull"]


def test_cli_build_refuses_a_bad_spec(tmp_path):
    spec = tmp_path / "s.json"
    spec.write_text(json.dumps(dict(SPEC, cycles=99)))
    r = subprocess.run([sys.executable, os.path.join(HERE, "mf_program.py"), "build", "--spec", str(spec),
                        "--out", str(tmp_path / "x.xlsx")], capture_output=True, text=True)
    assert r.returncode == 2 and "cycles" in r.stderr
    assert not (tmp_path / "x.xlsx").exists()


def test_real_export_round_trips(tmp_path):
    fx = fixture()
    if not fx:
        pytest.skip("fitness-manager's real-export fixture is not on this machine")
    progs = mf.read(fx)
    assert progs and all(p["days"] for p in progs)
    for p in progs:
        out = tmp_path / "rebuilt.xlsx"
        mf.build(p, str(out))
        assert mf.read(str(out))[0] == p
    names = {n.lower() for n in mf.known_names(fx)}
    for p in progs:
        assert mf.validate(p, names) == ([], [])
