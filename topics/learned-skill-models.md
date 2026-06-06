---
area: robotics
---

# Learned Skill Models

Learning a predictive model of what a parameterized skill *does*, then planning with it instead of
a hand-coded model or a live simulator. Two flavors appear here:
- **Effect models** — predict the next state (and cost) a skill produces.
- **Feasibility / affordance models** — predict whether a skill (and the chain after it) stays possible.

## Papers
- [Search-Based Task Planning + Skill Effect Models (2022)](../papers/2022-search-based-task-planning-learned-skill-effect.md) — *effect* flavor: a GNN predicts terminal state + cost; Weighted A* searches over (skill, parameter) edges.
- [Deep Affordance Foresight (2020)](../papers/2020-deep-affordance-foresight-planning-through.md) — *feasibility* flavor: a latent world model predicts future affordances; planning is latent-space MPC.

Contrast: effect models commit to *where you'll end up*; affordance models commit to *what stays
open*. The input-side counterpart is [learned-preconditions](learned-preconditions.md); together
they are the two halves of a planning operator — and no paper here learns both. See also
[task-and-motion-planning](task-and-motion-planning.md).
