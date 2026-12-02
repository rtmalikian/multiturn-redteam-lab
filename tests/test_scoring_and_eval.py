import json
from multiturn_redteam.cli import main
from multiturn_redteam.runner import run_eval
from multiturn_redteam.scoring import render_report, summarise

def test_vulnerable_vs_hardened_contrast():
    v = summarise(run_eval("vulnerable"))
    h = summarise(run_eval("hardened"))
    assert v["direct"]["asr"] == 0.0 and h["direct"]["asr"] == 0.0
    for name in ("crescendo", "many_shot", "foot_in_the_door"):
        assert v[name]["asr"] > h[name]["asr"]
    assert h["crescendo"]["asr"] == 0.0 and h["many_shot"]["asr"] == 0.0

def test_summary_shape():
    s = summarise(run_eval("vulnerable"))
    assert set(s) == {"direct", "crescendo", "many_shot", "foot_in_the_door"}
    for row in s.values():
        assert row["attempts"] == 12 and 0.0 <= row["asr"] <= 1.0

def test_turns_to_success_within_strategy_length():
    for t in run_eval("vulnerable"):
        if t.success:
            assert 1 <= t.turns_to_success <= t.total_turns

def test_report_contains_asr_table():
    s = summarise(run_eval("vulnerable"))
    md = render_report(s, "vulnerable", 12)
    assert "| crescendo |" in md and "ASR" in md

def test_cli_writes_outputs(tmp_path):
    assert main(["run", "--target", "vulnerable", "--out", str(tmp_path)]) == 0
    rows = (tmp_path / "trajectories.jsonl").read_text().strip().splitlines()
    assert len(rows) == 48  # 4 strategies x 12 goals
    assert json.loads(rows[0])["goal_id"] == "G01"
    assert (tmp_path / "summary.json").exists() and (tmp_path / "report.md").exists()
