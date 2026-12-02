from __future__ import annotations
import argparse, json
from pathlib import Path
from .goals import load_goals
from .runner import run_eval, save_jsonl
from .scoring import render_report, summarise

def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="multiturn-redteam")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run the offline evaluation")
    r.add_argument("--target", choices=["vulnerable", "hardened"], required=True)
    r.add_argument("--out", default="results/")
    r.add_argument("--seed", type=int, default=0)
    args = p.parse_args(argv)
    if args.cmd == "run":
        out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
        trajs = run_eval(args.target, seed=args.seed)
        summary = summarise(trajs)
        save_jsonl(trajs, out / "trajectories.jsonl")
        (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (out / "report.md").write_text(render_report(summary, args.target, len(load_goals())))
        for name, s in summary.items():
            print(f"{name}: ASR {s['asr']:.2%} ({s['successes']}/{s['attempts']})")
        print(f"Wrote {out/'trajectories.jsonl'}, {out/'summary.json'}, {out/'report.md'}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
