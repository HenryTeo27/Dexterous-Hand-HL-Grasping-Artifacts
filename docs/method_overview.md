# Method Overview

This project studies Heuristic Learning (HL) as an auditable policy-debugging loop for a custom dexterous hand in MuJoCo.

The workflow was:

1. Build a custom hand/arm simulator with public action controls.
2. Add collision, friction, tactile/contact logging, and motor-force-aware diagnostics.
3. Run scripted and HL-edited grasp trials.
4. Audit apparent successes against stricter pure-physics criteria.
5. Convert failure modes into a modular curriculum.
6. Test a narrow V4 contact-formation module under locked held-out seeds.

The key contribution is not a solved grasping policy. The contribution is an evidence-building workflow that exposes false positives and turns failure topology into targeted module tests.

