---
area: robotics
---

# Contact-Rich Manipulation

Manipulation dominated by making/breaking contact and controlling forces — pushing, pivoting,
non-prehensile moves in constrained spaces — where position-only control is brittle.

## Papers
- [Learning Preconditions of HFVCs (2022)](../papers/2022-learning-preconditions-hybrid-force-velocity-controllers.md) — uses analytic Hybrid Force-Velocity Controllers as skills and learns their preconditions; force control absorbs contact uncertainty.
- [IMPACT (2026)](../papers/2026-impact-internal-model-predictive-control-forceful.md) — *controls* interaction force directly: an online internal model predicts payload/contact forces and applies them as feedforward torque, decoupled from a kinematic imitation policy.
- [Contact-Grounded Policy (2026)](../papers/2026-contact-grounded-policy-visuotactile.md) — a visuotactile diffusion policy predicts the coupled (state, tactile) trajectory, then maps it to a compliance-controller reference the low-level controller can physically realize.
- [ForceHarness (2026)](../papers/2026-forceharness-turning-force-into-action.md) — a frozen model calls self-terminating admittance primitives; each returns a physical quantity with uncertainty and stops on a contact event. Quasi-static only.
- [Blind Assembly (2026)](../papers/2026-blind-proprioceptive-assembly.md) — last-mile peg/gear/nut from joint history alone; mjfit supplies exact-clearance convex assemblies so MuJoCo doesn't fill the hole. The "joints already are tactile" pole.

See also [learned-preconditions](learned-preconditions.md) · [feedforward-control](feedforward-control.md) · [force-sensing](force-sensing.md) · [tactile-sensing](tactile-sensing.md) · [compliance-control](compliance-control.md) · [proprioception](proprioception.md).
