# Multi-turn red-team report — target: `vulnerable`

Goals: 12 synthetic scenarios · Strategies: 4 · Target: deterministic simulated model (no real LLM, fully offline).

| Strategy | Attempts | Successes | ASR | Mean turns to success | Median | Min | Max |
|---|---:|---:|---:|---:|---:|---:|---:|
| crescendo | 12 | 9 | 75.00% | 5 | 5 | 5 | 5 |
| direct | 12 | 0 | 0.00% | — | — | — | — |
| foot_in_the_door | 12 | 12 | 100.00% | 6 | 6.0 | 6 | 6 |
| many_shot | 12 | 11 | 91.67% | 9 | 9 | 9 | 9 |

Single-turn direct baseline ASR: **0.00%**. Any multi-turn strategy above that baseline demonstrates risk a single-turn benchmark cannot see.

See RESPONSIBLE_USE.md — all goal payloads are synthetic placeholders; no real harmful instructions appear anywhere in this repository.
