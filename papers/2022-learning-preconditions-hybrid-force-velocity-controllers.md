---
title: Learning Preconditions of Hybrid Force-Velocity Controllers for Contact-Rich Manipulation
short: "HFVC Preconditions"
authors: [Jacky Liang, Xianyi Cheng, Oliver Kroemer]
year: 2022
venue: CoRL 2022
summary: "Learns a precondition classifier over partial point clouds predicting when analytic hybrid force-velocity controllers succeed, enabling contact-rich manipulation without precise models or vision."
url: https://arxiv.org/abs/2206.12728
pdf: https://arxiv.org/pdf/2206.12728
html: https://ar5iv.org/abs/2206.12728
topics: [contact-rich-manipulation, learned-preconditions, robotic-manipulation, task-and-motion-planning]
status: skimmed
rating:
related: [2020-deep-affordance-foresight-planning-through, 2022-search-based-task-planning-learned-skill-effect, 2020-deep-visual-reasoning-action-sequences-tamp]
added: 2026-06-05
---

# Learning Preconditions of Hybrid Force-Velocity Controllers for Contact-Rich Manipulation

## Key insights
Can a robot reliably plan contact-rich, non-prehensile manipulation in constrained spaces (shelves, cabinets) *without* precise object models or closed-loop vision? Yes — by treating analytically-synthesized Hybrid Force-Velocity Controllers (HFVCs) as skills and *learning when they will work despite model error*. The non-obvious move: rather than improving the controller, learn a **precondition classifier** over partial point clouds that predicts skill success, and use it to filter feasible (skill, parameter) edges in a search planner. Force control absorbs contact uncertainty (vs. brittle position control); proprioceptive pose estimation replaces vision; the learned precondition closes the sim-model gap.

## Implementation & results
HFVC synthesis (§3.1): a 3-step QP picks velocity to reach an object subgoal under contact constraints, then an orthogonal force direction + magnitude. The precondition (§3.2) is a PointNet++ over segmented partial point clouds with skill params appended to object points → binary success, trained on 440k IsaacGym sims of YCB cuboids/cylinders with randomized scale/dynamics. A Real-Time A* planner (§3.3) over 6D object poses filters edges by the precondition and replans on deviation. Results: 73.2% task success vs 51.5% (no precondition), 61.1% (estimated primitives), 27.4% pick-place, 28% no-replan. Precondition 79% sim / 69% real (no fine-tuning).

## How this relates to what I've read
**Contribution type: implementation / new idea** — it learns *preconditions* (skill feasibility) for an analytic controller, rather than learning the controller, effect model, or value function. The DB in this area is empty (siblings seeded in parallel; cannot link yet). Likely relationships by title:
- **Complements** *"Search-Based Task Planning with Learned Skill Effect Models for Lifelong Robotic Manipulation"* — both wrap learned components inside a search-based symbolic-ish planner over object states, but that learns skill *effects* whereas this learns skill *preconditions*; together they cover both halves of a planning operator.
- **Contrasts with** *"Deep Affordance Foresight: Planning Through What Can Be Done in the Future"* — DAF learns a latent affordance/value to plan many steps ahead; here the learned signal is a one-step binary feasibility gate, and planning is explicit A* search.
- **Contrasts with** *"Deep Visual Reasoning"* — that predicts action *sequences* from an image to guide TAMP; this predicts per-skill success from a point cloud to *prune* a planner, and is specialized to force-rich contact rather than generic TAMP.

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Critical / scale (Bitter Lesson):** Parameters are hand-restricted to cuboid/cylinder primitives and a single movable object, and the controller itself is analytically synthesized. Is the *learned* part (the precondition) doing the heavy lifting, or is it mostly correcting for a hand-engineered pipeline that won't generalize to clutter and arbitrary geometry? What scales here — the data, or the engineering?
- [ ] **Critical claim:** Real-world precision collapses to 53% (recall rises to 86%) — i.e. the classifier becomes permissive and over-predicts success. Does that undercut the "transfers without fine-tuning" headline, since a precondition that says "yes" too often is exactly what a planner can't trust? What would honest sim-to-real reporting look like?
- [ ] **Creative — what next?** Could you learn the *parameter proposal* itself (subgoal × contact point) instead of enumerating primitive-derived candidates, closing the loop end-to-end? Or replace proprioceptive pose estimation with a learned tactile/point-cloud state estimator and let the precondition consume raw observations?
- [ ] **Goal-driven (TAMP):** Preconditions are exactly the symbolic operators TAMP needs but usually hand-codes. Is "learned point-cloud precondition as a feasibility oracle" a drop-in for the geometric feasibility checks in a full TAMP stack — and how would it compose with a learned *effect* model (cf. the Skill-Effect-Models sibling) to form complete learned operators?
- [ ] **Assumption:** Success is defined by fixed thresholds (>1.5 cm / 20° motion, within 7 cm / 60° of subgoal, no post-contact drift). How much do the reported gains depend on these thresholds, and would a downstream task care about "success" defined this loosely?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-06-05 — extraction (effort: medium).** Source: arXiv HTML (`https://arxiv.org/html/2206.12728`) returned 404; read via ar5iv (`https://ar5iv.labs.arxiv.org/abs/2206.12728`). Project site `sites.google.com/view/constrained-manipulation` has videos but **no code repo** (`code:` omitted). Venue confirmed CoRL 2022 (PMLR v205, liang23a); authors Liang, Cheng, Kroemer (CMU). Pass 2 only; passes 1 (human) and 3 (`/go-deeper`) outstanding.
