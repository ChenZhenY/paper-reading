---
area: robotics
---

# Learned Preconditions

Learning *when* a skill will succeed — a feasibility gate over states — and using it to prune a
planner's search, instead of hand-coding symbolic preconditions.

## Papers
- [Learning Preconditions of HFVCs (2022)](../papers/2022-learning-preconditions-hybrid-force-velocity-controllers.md) — PointNet++ predicts per-skill success for contact-rich controllers; filters A* edges.
- [Deep Visual Reasoning (2020)](../papers/2020-deep-visual-reasoning-action-sequences-tamp.md) — predicts *sequence-level* feasibility from a scene image (argues whole-skeleton prediction beats single-step preconditions).

Open tension: **single-step vs sequence-level** feasibility. The effect-side counterpart is
[learned-skill-models](learned-skill-models.md).
