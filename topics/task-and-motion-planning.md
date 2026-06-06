---
area: robotics
---

# Task and Motion Planning (TAMP)

Planning that jointly chooses a discrete sequence of skills/actions *and* their continuous motion
parameters so the whole plan is geometrically and physically feasible. Every paper here attacks
TAMP's core bottleneck — the cost of searching for a feasible plan — by *learning* part of the
planner.

## Papers
- [Deep Visual Reasoning (2020)](../papers/2020-deep-visual-reasoning-action-sequences-tamp.md) — predicts feasible action *skeletons* from a scene image to guide an exact solver.
- [Deep Affordance Foresight (2020)](../papers/2020-deep-affordance-foresight-planning-through.md) — drops the symbolic planner for latent-space MPC over predicted future affordances.
- [Search-Based Task Planning + Skill Effect Models (2022)](../papers/2022-search-based-task-planning-learned-skill-effect.md) — searches over continuous skills using learned effect models; no symbolic operators.
- [Learning Preconditions of HFVCs (2022)](../papers/2022-learning-preconditions-hybrid-force-velocity-controllers.md) — learns when contact-rich skills are feasible, to prune planner edges.

## Map

```mermaid
graph TD
  subgraph guide["Learn to GUIDE an exact planner"]
    DVR["Deep Visual Reasoning (2020)"]
    HFVC["Learned Preconditions HFVC (2022)"]
  end
  subgraph model["Learn the MODEL, plan inside it"]
    DAF["Deep Affordance Foresight (2020)"]
    SEM["Skill Effect Models (2022)"]
  end
  DVR -- "seq-level vs single-step feasibility" --> HFVC
  DAF -- "feasibility-foresight vs full effects" --> SEM
  SEM -- "effects vs preconditions (two halves of an operator)" --> HFVC
  DAF -- "both forecast multi-step achievability" --> DVR
```

**The shape of the area.** All four learn a component to beat TAMP's combinatorial feasibility
search, and they split cleanly on *what* they learn. **Guide-the-planner** work (Deep Visual
Reasoning, Learned Preconditions) keeps an exact solver and learns a feasibility signal to prune
it; the live tension there is *sequence-level* vs *single-step* prediction. **Learn-the-model**
work (Deep Affordance Foresight, Skill Effect Models) discards the symbolic planner and plans
inside a learned model; the tension there is predicting *feasibility/affordance* vs *full effects*.
The deepest contrast across the whole cluster is **effects vs preconditions** — the two halves of a
classical planning operator, each learned by a different paper, and **nobody here learns both at
once**. That's the obvious open gap.
