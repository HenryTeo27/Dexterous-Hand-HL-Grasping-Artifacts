# Auditable Heuristic Learning for Dexterous Grasping Development

This repository provides selected reproducibility artifacts for the paper:

**From False Positives to Failure Topologies: Heuristic Learning for Auditable Dexterous Grasping Development.**

It is a clean public artifact repository for readers and reviewers. It is **not** the full internal development workspace.

## Paper

- PDF: [`paper/paper_v4_3.pdf`](paper/paper_v4_3.pdf)
- Citation: [`paper/citation.bib`](paper/citation.bib)
- Zenodo: https://doi.org/10.5281/zenodo.20729635

## What This Repository Supports

- V3 false-positive audit for historical assisted/stabilized demonstrations.
- V3 strict negative results under a locked no-stabilizer evaluator.
- V4 contact-formation pilot under a locked contact-only gate.
- Claim checking scripts for the headline numbers used in the paper.

## What This Repository Does Not Claim

- It does not claim solved dexterous grasping.
- It does not claim 15-second strict long-hold success.
- It does not claim broad object generalization.
- It does not claim sim-to-real transfer.
- It does not claim that Heuristic Learning replaces RL, imitation learning, diffusion policies, or robot foundation models.

## Quick Verification

Run from the repository root:

```bash
python scripts/check_v3_claims.py
python scripts/check_v4_contact_claims.py
python scripts/check_artifact_manifest.py
```

Expected headline output:

```text
V3 controlled baseline: 0/450 strict successes
V3 final-HL high-N: 0/150 strict successes
Historical assisted: 150/150 raw/support successes, 0/150 strict successes
Parameter-search held-out: 0/150 strict successes
V3 baseline: 0/50
Naive contact-only: 0/50
V4 topology-guided: 50/50
Claim check passed.
```

## Main Results

| Evidence slice | Claim-facing result | Interpretation |
|---|---:|---|
| V3 controlled baseline | 0/450 strict successes | Five policy families fail under strict no-stabilizer 15 s evaluation. |
| V3 final-HL high-N | 0/150 strict successes | The final V3 policy does not solve 15 s grasping. |
| Historical assisted audit | 150/150 raw/support, 0/150 strict | Earlier apparent successes were assisted/stabilized false positives. |
| Parameter search held-out | 0/150 strict successes | Numeric-only tuning did not solve the strict task. |
| V4 cube contact pilot | 0/50 baseline, 0/50 naive, 50/50 V4 | Topology-guided HL improves a locked contact-only module. |

The V4 result is **contact-only** and **single object family**. It is not a long-hold grasping result.

## Visual Evidence

These images are qualitative aids for understanding the simulator, the historical false-positive audit, and the V4 contact-only pilot. They are not numerical claim sources.

| System overview | Historical development trace |
|---|---|
| ![System overview](figures/system_overview.png) | ![Historical development trace](figures/historical_development_trace.png) |

| False-positive audit | V4 contact before/after |
|---|---|
| ![False-positive audit](figures/false_positive_audit.png) | ![V3/V4 before and after](figures/v3_v4_before_after.png) |

## Repository Structure

```text
paper/       PDF and citation entry
results/     Sanitized claim-facing CSV summaries
scripts/     Standalone claim checkers
figures/     Paper figures and public diagnostic figures
replays/     Selected replay command traces and before/after frames
configs/     Evaluator/contact-gate configs and held-out seed files
audit/       Lock reports, role audit, and artifact manifest
docs/        Method notes and claim boundaries
```

## Figures

Historical figures are diagnostic/development evidence only, not strict grasp success evidence.

- [`figures/system_overview.png`](figures/system_overview.png)
- [`figures/hl_loop.png`](figures/hl_loop.png)
- [`figures/false_positive_audit.png`](figures/false_positive_audit.png)
- [`figures/failure_distribution.png`](figures/failure_distribution.png)
- [`figures/topology_exit_gate.png`](figures/topology_exit_gate.png)
- [`figures/v4_contact_result.png`](figures/v4_contact_result.png)
- [`figures/v3_v4_before_after.png`](figures/v3_v4_before_after.png)
- [`figures/historical_development_trace.png`](figures/historical_development_trace.png)

## Selected Replays

- [`replays/v3_failure_pushed_object/`](replays/v3_failure_pushed_object/)
- [`replays/v4_contact_success/`](replays/v4_contact_success/)

These are qualitative examples. The claim numbers are computed from CSV summaries, not from selected screenshots.

## License

Code and scripts are released under the MIT License. Figures, tables, and data artifacts are released under CC BY 4.0 unless a source file states otherwise.

