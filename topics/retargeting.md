---
area: robotics
---

# retargeting

Mapping a source motion/behavior onto a different embodiment — here, human hand-object trajectories
onto a multi-fingered robot hand, bridging the morphology gap and the missing contact/force signal.
Distinct from *reconstructing* the reference in the first place.

- [[2026-do-as-i-do-dexterous-manipulation-data]] — dynamics-aware retargeting via SPIDER-style
  [mppi](mppi.md) in simulation, with warmup / force-perturbation / transition-reward to survive
  noisy reconstructed references.
- [[2026-morphometric-imitation-hand-retargeting-sim-to-real]] *(queued)* — contact-preserving *kinematic* retargeting across three hand morphologies (MMO), then residual RL for feasibility; the explicit-morphology counterpart to Do-as-I-Do's dynamics-first MPPI.
- [[2026-eigendexplore-structured-exploration-dexterous-manipulation]] — retargets a large human
  posture corpus separately to six robot hands, then uses each hand's PCA basis to improve SPIDER's
  sampling rather than as the motion target.

_These notes span reference reconstruction, morphology/contact mapping, and sampling priors._
