---
area: robotics
---

# variable-impedance

Learning or scheduling the *gains* of an impedance/compliance controller — stiffness (and damping)
that varies by task phase and direction — rather than commanding a fixed-gain controller. The
question is *where the robot may be soft*; the substrate that realizes the answer is
[compliance-control](compliance-control.md).

## Papers
- [[2010-learning-based-control-safe-hri-redundancies]] — **Calinon-VarStiff**: per-primitive 3×3
  stiffness ∝ inverse residual covariance of ~7 kinesthetic demos around DMP-like attractors; demo
  scatter read as a *tolerance map*, slack spent on human-safety compliance. State-only, no dynamics,
  no contact sensing — a prior, not a force controller.

_Contrast with the rest of the contact corner: [[2026-contact-grounded-policy-visuotactile]] holds
gains fixed and learns the reference; [[2026-impact-internal-model-predictive-control-forceful]]
holds the plan fixed and adds feedforward force. Only this topic varies the gains themselves._

See also [compliance-control](compliance-control.md) · [contact-rich-manipulation](contact-rich-manipulation.md) · [force-sensing](force-sensing.md).
