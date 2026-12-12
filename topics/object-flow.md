---
area: robotics
---

# object-flow

**Object-centric flow** — dense point-tracks / motion vectors of the *object* (not the robot) as the
intermediate representation between perception and action. Embodiment-agnostic: it specifies how the
object should move and leaves *how the robot achieves it* to a downstream executor. Distinct from
image-space optical flow, and a naming collision with **flow-matching** generative models
(see [diffusion-models](diffusion-models.md)) — different "flow" entirely.

- [[2026-f2f-ap-flow-to-future-async-policy]] — **F2F-AP**: *learns* to predict per-object flow one
  latency-window ahead, renders it into a synthesized future frame, and conditions a real-time async
  policy on it. Short-horizon, closed-loop, trained on demos. Also a narrow [world-model](world-models.md).
- [[2025-novaflow-zero-shot-manipulation-actionable-flow]] — **NovaFlow**: *distills* whole-task 3D
  object flow from an off-the-shelf generated video (depth-lift + 3D point tracking), then executes it
  analytically (Kabsch for rigid, particle-MPC for deformable). Long-horizon, open-loop, zero-shot, no training.

_Two poles of one interface: a learned short-horizon latency patch (F2F-AP) vs a distilled long-horizon
zero-shot plan (NovaFlow). Shared open thread — object flow is **contact-blind**: it nails object motion but
under-determines grasp/force, so the "last mile" dominates failures._
