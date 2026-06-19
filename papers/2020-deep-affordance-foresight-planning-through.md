---
title: "Deep Affordance Foresight: Planning Through What Can Be Done in the Future"
short: "DAF"
authors: [Danfei Xu, Ajay Mandlekar, Roberto Martín-Martín, et al.]
year: 2020
venue: ICRA 2021
summary: "Redefines affordances recursively — whether future skill-chains stay feasible — so a robot chooses actions by what they enable downstream, learned from trial-and-error feasibility alone."
url: https://arxiv.org/abs/2011.08424
pdf: https://arxiv.org/pdf/2011.08424
html: https://ar5iv.org/abs/2011.08424
code: https://github.com/danfeiX/deftenv
topics: [affordances, task-and-motion-planning, learned-skill-models, robotic-manipulation]
status: skimmed
rating:
related: [2022-search-based-task-planning-learned-skill-effect, 2022-learning-preconditions-hybrid-force-velocity-controllers, 2020-deep-visual-reasoning-action-sequences-tamp]
added: 2026-06-05
---

# Deep Affordance Foresight: Planning Through What Can Be Done in the Future

## Key insights
Can a robot pick *which* feasible action to take now by reasoning about what actions it *enables later*? DAF answers yes: it redefines an affordance recursively — not the immediate effect of a skill, but whether a chain of future skills stays feasible toward the goal. The non-obvious move is making "afford-ability" the planning currency: a plan's cost is the product of predicted future feasibilities, so the same object gets grasped differently depending on the downstream task. It learns this partial world model purely from trial-and-error feasibility labels (kinematics + collision) — no task reward, no hand-designed symbolic preconditions.

## Implementation & results
Three nets over a learned latent: a (recurrent) latent dynamics model, a binary affordance predictor (BCE), and a skill-skeleton proposer (MLE). Planning is shooting MPC — sample skill sequences over horizon H, roll out latents, score by product of predicted affordances, execute first skill, replan. Trained jointly with multi-step "overshooting". On Tool-Use and a Kitchen domain (128×128 RGB), DAF beats goal-conditioned PlaNet (GC-PlaNet): stacking 0.7 vs 0.1; get-coffee 0.6 vs <0.2. Ablating the RNN collapses long-horizon stacking. Pretraining on get-tea then finetuning get-coffee reaches 0.6 in 300 episodes; GC-PlaNet shows no transfer. Sim-only.

## How this relates to what I've read
The database is empty — this is among the first notes — so relations are stated by title against three siblings being read in parallel. **Contribution type: a new idea** (recursive, future-aware affordance as the planning objective), realized as a model-based-RL implementation. It is the *learned, image-based, reward-free* counterpart to **"Search-Based Task Planning with Learned Skill Effect Models for Lifelong Robotic Manipulation"** — same goal (learn skill-transition models to plan multi-step manipulation) but DAF plans over predicted *feasibility chains* via MPC rather than searching learned effect models symbolically; the lifelong/transfer angle directly **complements** that paper's lifelong framing (DAF's get-tea→get-coffee transfer). It **complements** **"Learning Preconditions of Hybrid Force-Velocity Controllers for Contact-Rich Manipulation"**: both learn skill *feasibility/preconditions*, but DAF's affordance is recursive and goal-directed for planning, whereas that work learns single-skill preconditions for contact-rich control. It **contrasts with** **"Deep Visual Reasoning: Learning to Predict Action Sequences for TAMP from an Initial Scene Image"** — both go image→action-sequence for TAMP-style problems, but Deep Visual Reasoning predicts a discrete skeleton in one shot from the initial image to warm-start a classical TAMP solver, while DAF interleaves prediction and execution through a learned latent world model with no symbolic planner.

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Bitter Lesson / scaling (critical):** the planning "currency" is a *learned feasibility checker* whose training labels come from a privileged simulator oracle (kinematics + collision). Is DAF a general method that scales with data, or does it just relocate hand-engineered knowledge from symbolic preconditions into the simulator's feasibility function — and what survives when that oracle is replaced by noisy real-world depth/octomaps?
- [ ] **Weakest claim:** baselines are only GC-PlaNet and an RNN-ablation. With no comparison against a classical TAMP planner with learned preconditions (e.g. the skill-effect-models sibling) or against ground-truth affordances, how much of the win is the *future-aware* affordance idea versus simply having a better-shaped self-supervised signal than goal-image reconstruction?
- [ ] **Does the product-of-affordances objective actually capture "foresight"?** Multiplying per-step feasibilities assumes a kind of independence and ignores task progress/value — is this genuinely reasoning about the future, or a feasibility filter that gets lucky because feasibility correlates with goal-reachability in these two hand-built domains?
- [ ] **What would you do next (creative)?** Swap the naive sampling-based parameter optimizer for CEM/gradient planning, and the deterministic latent for a genuinely stochastic world model — does foresight hold under stochastic dynamics, or does the affordance-product objective degrade? Could the recursive affordance be distilled into a value function and dropped into a real TAMP solver as a learned heuristic?
- [ ] **Goal-driven (your TAMP/manipulation work):** the released `deftenv` repo ships *environments only*, not the DAF algorithm. For a research program on learned-precondition TAMP, is "affordance as recursive feasibility" a better abstraction to build on than learned symbolic skill-effect models — and which composes more naturally with an off-the-shelf task planner?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-06-05 — Extraction (effort: HIGH).** Source read: ar5iv HTML at `https://ar5iv.labs.arxiv.org/abs/2011.08424` (arXiv `2011.08424`; arxiv.org/html 404s for this pre-2022 paper). Confirmed title/authors/venue/abstract from the arXiv abs page (ICRA 2021; Xu, Mandlekar, Martín-Martín, Zhu, Savarese, Fei-Fei).
- **Code (HIGH):** project page `sites.google.com/stanford.edu/daf` links `https://github.com/danfeiX/deftenv`. Fetched its README — it is the **simulation environments + assets only** (tasks `ToolStackAP`, `KitchenDualCoffeeAP`; PyBullet, kitchen env by W. Shen, planning utils from Caelan Garrett's pybullet-planning), with demo-collection (`kitchen_main.py`) and HDF5 data-extraction scripts. The full DAF training/planning code is **not** in the public repo — implementation summary above is grounded in the paper + this repo's env/task names.
- **Related work checked (HIGH):** surveyed deep affordance-learning for manipulation (e.g. RLAfford / End-to-End Affordance Learning, ICRA 2023; affordance-guided RL) to situate DAF's *recursive/future-aware* affordance against the more common *visual/contact-affordance-as-immediate-prior* line — DAF is distinctive in making affordance the recursive planning objective rather than a one-step actionability map.
- **Deep links:** affordance def — Definition 1 / Eq. 1, §III-B ([#S3.SS2](https://ar5iv.org/abs/2011.08424#S3.SS2)); plan completion = product of future affordances — Eq. 4, §III-C ([#S3.SS3](https://ar5iv.org/abs/2011.08424#S3.SS3)); Tool-Use results & GC-PlaNet gap — Fig. 2, §IV-A ([#S4.F2](https://ar5iv.org/abs/2011.08424#S4.F2)); transfer get-tea→get-coffee — Fig. 5, §IV-B ([#S4.F5](https://ar5iv.org/abs/2011.08424#S4.F5)). PDF fallback: [pdf p.1](https://arxiv.org/pdf/2011.08424#page=1).
