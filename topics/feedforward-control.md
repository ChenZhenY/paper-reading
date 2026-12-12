---
area: robotics
---

# feedforward-control

Predicting environment/contact dynamics and compensating them *ahead of* feedback — a fast inner
loop (often a learned forward/internal model) that emits feedforward force/torque so a slower
planner can stay dynamics-agnostic. The "sys0" reactive substrate beneath a policy. Distinct from
[force-sensing](force-sensing.md) (force measured to produce *labels*) and narrower than
[contact-rich-manipulation](contact-rich-manipulation.md) (the manipulation regime): here the
emphasis is the *predictive feedforward* mechanism itself.

## Papers
- [[2026-impact-internal-model-predictive-control-forceful]] — cerebellum-inspired internal model,
  learned online from joint-torque residuals, runs at 1000 Hz to predict payload/contact forces and
  apply them as feedforward torque, decoupled from a 30 Hz imitation policy.

See also [contact-rich-manipulation](contact-rich-manipulation.md) · [real-time-control](real-time-control.md) · [force-sensing](force-sensing.md).
