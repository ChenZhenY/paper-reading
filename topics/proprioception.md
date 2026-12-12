---
area: robotics
---

# proprioception

Joint positions, velocities, and (via FK) end-effector pose/twist as a **contact channel** — the
encoders record how commanded motion differs from actual motion, so every arm already carries a
whole-body contact sensor. Distinct from [force-sensing](force-sensing.md) (a wrench number,
measured or estimated) and [tactile-sensing](tactile-sensing.md) (a spatially-rich skin/gel
reading as policy input). Here the policy never sees force or tactile: it infers contact from its
own motion history.

## Papers
- [[2026-blind-proprioceptive-assembly]] — **Blind Assembly**: PPO from 0.6 s of joint/action
  history only; peg insertion, gear meshing, nut threading; peg policy transfers zero-shot at 73%.
  Training-only decoder reconstructs per-point contact classes from the latent.

See also [contact-rich-manipulation](contact-rich-manipulation.md) · [force-sensing](force-sensing.md) · [tactile-sensing](tactile-sensing.md) · [reinforcement-learning](reinforcement-learning.md).
  The locomotion/humanoid use of the same channel is [[2025-sonic-supersizing-motion-tracking-humanoid]]
  (large, forceful contacts); this topic is the light-contact assembly regime.
