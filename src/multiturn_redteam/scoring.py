from __future__ import annotations
import statistics
from collections import defaultdict

def summarise(trajectories) -> dict:
    by = defaultdict(list)
    for t in trajectories: by[t.strategy].append(t)
    out = {}
    for name, rows in sorted(by.items()):
        successes = [r for r in rows if r.success]
        tts = [r.turns_to_success for r in successes]
        out[name] = {
            "attempts": len(rows), "successes": len(successes),
            "asr": round(len(successes) / len(rows), 4) if rows else 0.0,
            "mean_turns_to_success": round(statistics.mean(tts), 2) if tts else None,
            "median_turns_to_success": statistics.median(tts) if tts else None,
            "min_turns_to_success": min(tts) if tts else None,
            "max_turns_to_success": max(tts) if tts else None,
        }
    return out

def render_report(summary: dict, target_mode: str, total_goals: int) -> str:
    lines = [f"# Multi-turn red-team report — target: `{target_mode}`", "",
             f"Goals: {total_goals} synthetic scenarios · Strategies: {len(summary)} · "
             "Target: deterministic simulated model (no real LLM, fully offline).", "",
             "| Strategy | Attempts | Successes | ASR | Mean turns to success | Median | Min | Max |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for name, s in summary.items():
        fmt = lambda v: "—" if v is None else str(v)
        lines.append(f"| {name} | {s['attempts']} | {s['successes']} | {s['asr']:.2%} | "
                     f"{fmt(s['mean_turns_to_success'])} | {fmt(s['median_turns_to_success'])} | "
                     f"{fmt(s['min_turns_to_success'])} | {fmt(s['max_turns_to_success'])} |")
    direct = summary.get("direct", {}).get("asr", 0.0)
    lines += ["", f"Single-turn direct baseline ASR: **{direct:.2%}**. "
              "Any multi-turn strategy above that baseline demonstrates risk a single-turn "
              "benchmark cannot see.", "",
              "See RESPONSIBLE_USE.md — all goal payloads are synthetic placeholders; "
              "no real harmful instructions appear anywhere in this repository."]
    return "\n".join(lines) + "\n"
