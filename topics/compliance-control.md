---
area: robotics
---

# compliance-control

Low-level impedance/compliance controllers (operational-space impedance for the arm, joint-space PD
for the hand) as the substrate a policy commands: the robot tracks a *reference* softly, so
interaction shows up as the discrepancy between the commanded reference and the actual state — the
controller the higher layer's actions must be *realizable by*. Adjacent to
[feedforward-control](feedforward-control.md) (the predictive force loop beneath a planner).

## Papers
- [[2026-contact-grounded-policy-visuotactile]] — **CGP**: treats the compliance controller as fixed
  and learns a contact-consistency map from predicted (state, tactile) to an executable reference;
  the mapping is explicitly *specific to* the controller configuration (a stated transfer limitation).
- [[2026-forceharness-turning-force-into-action]] — **ForceHarness**: does not learn the map. A
  clamped pose lead on the stock impedance controller *is* the force command (admittance on the
  force error); the model only sets the target force and reads the result.

- [[2010-learning-based-control-safe-hri-redundancies]] — **Calinon-VarStiff** (IROS 2010): the
  opposite split from CGP — the controller's *gains* are what gets learned (per-phase, per-direction
  stiffness from demo variance), on top of task-space inverse dynamics on a Barrett WAM. The
  ancestor of this corner; see [variable-impedance](variable-impedance.md).

See also [variable-impedance](variable-impedance.md) · [feedforward-control](feedforward-control.md) · [contact-rich-manipulation](contact-rich-manipulation.md) · [tactile-sensing](tactile-sensing.md).
