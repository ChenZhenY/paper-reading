---
area: robotics
---

# motion-tracking

Training a control policy to **track reference motion** — follow a stream of target poses/keypoints
(typically human mocap retargeted to the robot) as closely as physics allows. Attractive because it
gives **dense, per-frame supervision with no reward engineering**: the reference *is* the target, so
the reward is mostly a tracking error. Positioned (in [[2025-sonic-supersizing-motion-tracking-humanoid]])
as a *scalable* pretraining task for [humanoid-control](humanoid-control.md) — the controller absorbs
human-motion priors from large mocap corpora, and a quantized bottleneck over the tracked motion becomes
a reusable control interface.

## Papers
- [[2025-sonic-supersizing-motion-tracking-humanoid]] — **SONIC**: PPO tracking of 700 h / 100M+ mocap
  frames; the tracking bottleneck (FSQ "universal motion token") doubles as the API a high-level VLA
  emits into.

_(Contrast with the [reinforcement-learning](reinforcement-learning.md) framing where the goal is to
*exceed* the data: tracking aims to faithfully *reproduce* reference motion, using RL only as the
physics-feasible-imitation solver.)_
