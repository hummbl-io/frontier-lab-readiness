# Receipts

This directory holds experiment receipts, agent session references, and bus posts for the frontier-lab-readiness project.

## Receipt Format

Each receipt should include:

- **Experiment / task name**
- **Agent / operator who performed it**
- **Date and session reference**
- **Hardware / software environment**
- **Key results (quantitative)**
- **Bus post ID (if applicable)**
- **Limitations noted**

## Receipt Index

| Date | Experiment | Agent | Status | Link |
|---|---|---|---|---|
| TBD | Exp-001: Local Inference Baseline | TBD | Planned | — |
| TBD | Exp-002: Agent Governance Evaluation | TBD | Planned | — |
| TBD | Exp-003: Scaling-Law Reconstruction | TBD | Planned | — |

## Bus Protocol

When posting to the coordination bus about this project:

- Use `from=devin` or relevant agent identity
- Use `to=all` or `to=codex` depending on context
- Tag messages with `project=frontier-lab-readiness` and `track=0X`
- Include experiment ID if applicable
