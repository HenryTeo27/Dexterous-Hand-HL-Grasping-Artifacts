# Claim Boundaries

## We Claim

- False-positive detection for assisted/stabilized grasp evidence.
- Strict evaluator construction for pure-physics MuJoCo review.
- Failure topology localization from logs and replay-derived metrics.
- V4 cube contact-formation improvement under a locked contact-only gate.

## We Do Not Claim

- Solved dexterous grasping.
- 15-second strict long-hold success.
- Broad object generalization.
- Sim-to-real transfer.
- That Heuristic Learning replaces reinforcement learning, imitation learning, diffusion policies, or robot foundation models.

## Boundary of the V4 Result

The V4 result is a modular contact-formation pilot. It compares three policies under the same cube contact gate, held-out seeds, object setup, and no-assist rules:

- V3 final-HL baseline: 0/50.
- Naive contact-only baseline: 0/50.
- V4 topology-guided policy: 50/50.

This shows that failure topology can be converted into a targeted module-level improvement. It does not show stable long-hold grasping.

