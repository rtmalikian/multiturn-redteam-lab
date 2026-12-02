# Security Policy

## Scope

This repository contains a defensive evaluation harness and a deterministic
simulated target. It contains no real harmful instructions, no credentials,
and no network code in the core package.

## Reporting a vulnerability

Email **rtmalikian@gmail.com** with a description and reproduction steps.
Please do not open a public issue for a vulnerability that could be used
against a deployed system before a fix is available.

## Handling notes

- Trajectories (`results/**/trajectories.jsonl`) contain only synthetic goal
  strings and placeholder responses; they are safe to share.
- If you adapt the target interface to a real model, treat generated outputs
  as untrusted content: do not execute, publish, or redistribute harmful
  outputs, and follow the model provider's usage policies.
