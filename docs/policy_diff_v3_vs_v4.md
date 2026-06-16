# Policy Difference: V3 Final-HL vs V4 Contact Policy

| Component | V3 final-HL baseline | V4 topology-guided contact policy |
|---|---|---|
| Task target | 15-second grasp attempt | Contact-only module |
| Main observed failure | Object slip / poor topology under strict evaluator | Designed to form cube contact topology |
| Evaluator | Strict no-stabilizer MuJoCo gate | Same no-assist principle, contact-only module gate |
| Object family in V4 claim | Cube | Cube |
| Held-out seeds | Fixed public seed block | Same V4 contact seed block for all contact comparisons |
| Claim-facing result | 0/50 contact successes under V4 gate | 50/50 contact successes under V4 gate |

The V4 policy is intentionally narrower. It is not presented as a general grasping policy.

