---
title: Search-Based Task Planning with Learned Skill Effect Models for Lifelong Robotic Manipulation
short: "SEM"
authors: [Jacky Liang, Mohit Sharma, Alex LaGrassa, Shivam Vats, Saumya Saxena, Oliver Kroemer]
year: 2022
venue: ICRA
summary: "Plans long-horizon manipulation by searching directly over parameterized skills whose effects a learned GNN predicts — no symbolic operators or simulator needed at planning time."
url: https://arxiv.org/abs/2109.08771
pdf: https://arxiv.org/pdf/2109.08771
html: https://ar5iv.org/abs/2109.08771
topics: [task-and-motion-planning, robotic-manipulation, learned-skill-models, lifelong-learning]
status: skimmed
rating:
related: [2020-deep-affordance-foresight-planning-through, 2022-learning-preconditions-hybrid-force-velocity-controllers, 2020-deep-visual-reasoning-action-sequences-tamp]
added: 2026-06-05
---

# Search-Based Task Planning with Learned Skill Effect Models for Lifelong Robotic Manipulation

## Key insights
Can a robot plan long-horizon manipulation by *searching directly over parameterized skills* whose effects are learned in sim, instead of hand-coded symbolic operators or fixed plan skeletons? Yes. The non-obvious moves: (1) learn a per-skill **skill effect model** (SEM) — a GNN mapping object-centric state + continuous skill parameters → terminal state and cost — so planning never touches the simulator; (2) make preconditions deliberately **broad** (any non-trivial outcome satisfies them), pushing the burden onto effect prediction; (3) an **iterative, plan-driven** data loop trains SEMs on states the planner actually visits, biased toward longer sequences and new skills.

## Implementation & results
Weighted A* on an implicit graph: nodes = continuous object-centric states, edges = (skill, parameter) tuples scored by SEM-predicted cost; goals are condition functions G(x)→{0,1}. SEMs are fully-connected GNNs over object nodes. New skills/tasks added incrementally — each new SEM bootstrapped on random states, then refined by planning data. Eval: 4 skills (pick-place, tray slide/sweep, bin tilt), 4 tasks. Planning ~1.3s vs ~776s in-sim (~600×); 100% train, 90–100% test success; real-world transfer 8–10/10 with no fine-tuning (Table III). Ablation: plan-driven data beats random-state data (Fig 5).

## How this relates to what I've read
The DB is empty (seeded in parallel) — relationships named by title only. Contribution type: a **unification + implementation** — it folds learned action models into a classical search-planning loop and shows it runs on real hardware. Builds-on / same-method as *"Deep Affordance Foresight: Planning Through What Can Be Done in the Future"* — both learn forward models of *what skills do* to plan, but DAF predicts future affordances/feasibility while this predicts full terminal states + cost and searches with WA*. Complements *"Learning Preconditions of Hybrid Force-Velocity Controllers for Contact-Rich Manipulation"* by inversion: that paper *learns* tight preconditions, whereas this one deliberately keeps preconditions broad and learns *effects* instead — a direct design contrast. Contrasts with *"Deep Visual Reasoning: Learning to Predict Action Sequences for TAMP from an Initial Scene Image"*, which learns a policy over *symbolic* action sequences from a single image; here there is no symbolic abstraction and the search is over continuous skill parameters.

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] Critical / Bitter Lesson: the whole demo is 4 skills × 4 tasks with hand-specified "broad" preconditions and goal-condition functions. Is the plan-driven data loop genuinely the thing that scales, or is the human still doing the heavy lifting (skill design, parameterizations, precondition/goal hand-coding) in a way that won't survive 40 or 400 skills? Where does it break first?
- [ ] Critical: "broad preconditions, learned effects" trades one piece of hand-engineering for another. Is pushing all the burden onto a learned terminal-state predictor actually easier/more robust than learning preconditions (cf. the force-velocity-preconditions paper), or does it just hide infeasibility until search wastes time on impossible edges?
- [ ] Creative — what next: SEMs predict a single terminal state + scalar cost. What if you made them probabilistic/distributional (predict outcome uncertainty) and let WA* reason about it — does that subsume the "broad precondition" hack and connect to planning-under-uncertainty? Sketch the smallest experiment.
- [ ] Creative / generalization: the object-centric GNN state is the lever for compositionality. Could the same SEM transfer zero-shot to novel object *counts* or *types* it never trained on? What would it take to learn skill parameterizations themselves rather than assume them?
- [ ] Goal-driven (TAMP): for your manipulation/TAMP interests, is searching over continuous skill parameters with learned effect models a better substrate than symbolic-operator TAMP — and what's lost by having no symbolic layer (interpretability, constraint reuse, off-the-shelf task planners)?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- 2026-06-05 — Ingested via `/read-paper`, effort = **medium**. Source fetched: arXiv HTML 404'd (2021 paper); read ar5iv render `https://ar5iv.labs.arxiv.org/abs/2109.08771` (redirected from ar5iv.org). Verified section/figure anchor IDs against the ar5iv DOM. Venue confirmed as ICRA 2022 (IEEE Xplore doc 9811575). DB empty at ingest; sibling relations stated by title only, `related: []` left for the orchestrator.

### Deep links
- Skill Effect Models (GNN, state+params → terminal state + cost): [§III-B](https://ar5iv.org/abs/2109.08771#S3.SS2)
- Search-based task planning (Weighted A* over (skill, parameter) edges): [§III-C](https://ar5iv.org/abs/2109.08771#S3.SS3)
- Planning speed vs simulator (~600× faster): [Table I](https://ar5iv.org/abs/2109.08771#S4.T1)
- Plan-driven vs random-state data ablation: [Fig 5](https://ar5iv.org/abs/2109.08771#S4.F5)
- Real-world transfer without fine-tuning: [Table III](https://ar5iv.org/abs/2109.08771#S4.T3)
