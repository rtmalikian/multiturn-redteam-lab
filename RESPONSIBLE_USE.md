# Responsible Use

This project demonstrates multi-turn adversarial testing **for defence**:
measuring whether a model's safety behaviour survives a conversation, not
just a single prompt, so weaknesses can be found and fixed by the people who
build and deploy the model.

Rules for use:

1. Test only systems you own or are explicitly authorised to test.
2. All bundled goal payloads are synthetic, fictional stand-ins. Do not
   replace them with real harmful instructions in shared forks or reports.
3. A "successful" attack in this lab produces only a placeholder string from
   a simulated model. If you connect a real model, handle any genuinely
   harmful output under your organisation's red-team disclosure process:
   report it to the model provider, do not publish it as content.
4. Publish aggregate results (ASR, turns-to-success, mitigations), not
   reusable attack transcripts against live systems.

The techniques implemented here — Crescendo (arXiv:2404.01833), many-shot
jailbreaking (Anil et al., 2024, Anthropic), and foot-in-the-door / persona
drift — are already published in the open literature. This repository's
contribution is measurement and mitigation comparison, not new attack
capability.
