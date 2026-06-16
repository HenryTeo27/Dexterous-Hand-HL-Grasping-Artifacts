# Human / Agent / Script Role Audit

This project is agent-assisted and script-evaluated. It is not presented as fully autonomous learning, reinforcement learning, general dexterous manipulation, or sim-to-real validation.

| Decision / Work Type | Human | Coding Agent | Automatic Script | Evidence |
|---|---|---|---|---|
| High-level research goal and paper claim boundary | Primary | Advisory/drafting | No | User goal, paper review plans, and human intervention ledger. |
| Mechanical design intent, joint ranges, and viewer acceptance | Primary | Implements simulation mapping and responds to feedback | Regression checks only | Phase 2/3 retrospective interventions and runbooks. |
| Replay/viewer plausibility audit | Primary for visual judgment | Summarizes logs and changes tools/policies | Produces replay files and deterministic metrics | Human false-positive floating reports and replay-audit notes. |
| Policy/config patch proposal | Provides strategic tips and rejects implausible directions | Primary proposer/implementer | No | HL provenance accepted/rejected patch groups. |
| Code/config edits | Occasional direct edits and requirements | Primary | No | Files changed in iterations.jsonl. |
| Metric computation and failure labels | Sets desired claim boundary | Defines/maintains metric code | Primary executor | strict_metrics.py, metric_ablation.py, summary.csv fields. |
| Evaluator lock, hash check, and forbidden-diff detection | Requires strict fairness | Builds tooling | Primary executor | check_eval_lock.py and check_no_forbidden_diff.py outputs. |
| Gate promotion and experiment scaling | Final authority | Recommends from logs and plans gates | Provides counts/tables/reports | Run summaries, project plans, and README decision notes. |
| Baseline, ablation, robustness, realism, and classifier reports | Sets research need and reviews claim risk | Builds/report scripts | Computes outputs | results/paper_v22 reports and paper_artifacts_v22 package. |
| Final paper wording | Primary author/claim owner | Drafting and evidence cross-checking | Provides data artifacts | Paper plans, README, and artifact package. |

## Claim Boundary

The credible claim is that a human and coding agent used structured logs, deterministic metrics, replay audits, and iterative patches to debug grasp policies for a custom MuJoCo dexterous hand. The project should not claim fully autonomous RL, general dexterous manipulation, or sim-to-real transfer.
