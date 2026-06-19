---
area: robotics
---

# reinforcement-learning

Learning policies / value functions from reward (or offline reward-labeled data) rather than
pure imitation — value functions, critics, policy improvement, offline & goal-conditioned RL.
Distinct from the imitation-learning that powers the [real-time-control](real-time-control.md)
cluster: RL methods aim to *exceed* the behavior they're trained on, not just execute it.

- [[2026-test-time-gradient-guidance-flow-policies-rl]] — **QGF**: do policy improvement at
  *test time* by guiding a flow policy's denoising with a learned critic's gradient (∇Q on a
  one-step denoised estimate, identity Jacobian). First RL note here; bridges to the flow-policy
  cluster ([[2025-real-time-chunking-action-flow-policies]]) via a *shared guidance mechanism but
  opposite compute goal* (spend more inference compute to raise return, vs RTC spending less to
  hide latency).

- [[2025-sonic-supersizing-motion-tracking-humanoid]] — **SONIC**: PPO as the *physics-feasible-imitation*
  solver for [motion-tracking](motion-tracking.md) — RL here doesn't try to exceed the data, it tracks
  700 h of mocap to distill human-motion priors into a humanoid whole-body controller (the opposite end
  from QGF's "spend compute to raise return").

_(Filed under `robotics` because RL enters this DB via robot/control policy learning; it may
graduate to its own area as non-control RL papers accumulate — `/reorganize` can re-derive.)_
