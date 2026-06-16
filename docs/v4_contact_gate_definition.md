# V4 Contact Gate Definition

The V4 contact-only gate is designed to test contact formation, not lift or long-hold success.

A passing row must satisfy the locked evaluator's contact-module criteria, including:

- target object contact;
- thumb-region contact;
- opposing digit/long-finger participation;
- bounded object displacement before useful contact;
- bounded final object displacement;
- no hidden contact stabilizer;
- no target object `qpos` edit after reset;
- no external object assist.

The public checker verifies the final boolean `module_gate_met` from the sanitized claim-facing CSVs.

