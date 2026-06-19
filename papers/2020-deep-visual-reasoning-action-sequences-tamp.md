---
title: "Deep Visual Reasoning: Learning to Predict Action Sequences for Task and Motion Planning from an Initial Scene Image"
short: "Deep Visual Reasoning"
authors: [Danny Driess, Jung-Su Ha, Marc Toussaint]
year: 2020
venue: "RSS 2020"
summary: "From one scene image, predicts feasible action sequences via per-object masks + a recurrent head, so the planner solves ~one trajectory optimization instead of exponential search."
url: https://arxiv.org/abs/2006.05398
pdf: https://arxiv.org/pdf/2006.05398
html: https://ar5iv.org/abs/2006.05398
topics: [task-and-motion-planning, robotic-manipulation, visual-reasoning, learned-preconditions]
status: skimmed
rating:
related: [2020-deep-affordance-foresight-planning-through, 2022-search-based-task-planning-learned-skill-effect, 2022-learning-preconditions-hybrid-force-velocity-controllers]
added: 2026-06-05
---

# Deep Visual Reasoning: Learning to Predict Action Sequences for Task and Motion Planning from an Initial Scene Image

## Key insights
Can a network look at one scene image and propose discrete action *sequences* that are likely motion-feasible, so the planner solves ~one trajectory optimization instead of searching exponentially many? Yes. The non-obvious moves: (1) predict whole-sequence feasibility, not per-action feasibility — the label asks "can this prefix complete?", capturing long-horizon dependencies a greedy precondition-checker misses; (2) encode *which* objects an action touches as binary image masks rather than fixed-length feature vectors, so a fixed-size CNN handles any number of objects; (3) a recurrent (GRU) head emits variable-length skeletons. Train on 2 objects, generalize to 1–5 and to unseen shapes.

## Implementation & results
CNN (3 conv layers → 100 feats, shared for scene+goal images) + one-hot action/goal encoder → 300-cell GRU → sigmoid feasibility per prefix. Supervised on 25,736 solvable 2-object scenes (102k feasible / 2.7M infeasible sequences) with weighted BCE. At test, the net guides a tree search over groundings: only expand/solve LGP (Logic-Geometric Programming) NLPs whose prediction > 0.5; threshold relaxes if a feasible node is under-rated, preserving completeness (Prop. 1). Results: 705× median speedup at length-6 plans; median 2.3s; ~1–2 NLP solves vs. exponential search; 3 timeouts vs. 132 for plain LGP; beats a single-step feasibility classifier (3 vs. 22 missed).

## How this relates to what I've read
The paper-reading DB is empty, so no `[[links]]` yet — relations stated by title for the orchestrator. **Contribution = new idea** (sequence-level, image-conditioned feasibility prediction as a TAMP heuristic), not just an implementation. It is the conceptual *foil* to **"Learning Preconditions of Hybrid Force-Velocity Controllers for Contact-Rich Manipulation"**: both learn feasibility, but that work predicts *single-action* preconditions for one controller, whereas this argues whole-sequence prediction beats greedy single-step checks (its own Section V-E baseline). It **complements** **"Deep Affordance Foresight"**, which also predicts what's achievable multiple steps ahead but via learned latent affordances/RL rather than supervised skeletons feeding an exact optimizer. It **contrasts with** **"Search-Based Task Planning with Learned Skill Effect Models for Lifelong Robotic Manipulation"**: that learns transition/effect models to *roll out* symbolic search and adapt over a lifetime; this learns no dynamics — it directly amortizes which skeletons are worth optimizing, from a single static image, with no lifelong/continual component.

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] Critical / Bitter Lesson: the win comes from image-mask object encoding + a small bespoke CNN trained on 2-object box scenes. Is "generalize to 5 objects / cylinders" real compositional generalization, or does it lean on hand-structured action-object encoding that a more general (e.g. set/graph/transformer or large pretrained vision) model would surpass once you scale data and clutter? Where does the depth-image + mask trick break (occlusion, articulated objects, non-tabletop)?
- [ ] Weakest claim: the 705× speedup and "~1 NLP solved" are vs. the authors' own LGP tree search on their own benchmark. How much is the heuristic vs. how brittle/uninformed the baseline search is — and does the completeness-preserving threshold relaxation quietly reintroduce exponential cost on the hard instances they don't highlight?
- [ ] Assumption to probe: it predicts feasibility from the *initial* image only, assuming the symbolic skeleton + final optimizer determine success. When does a single-shot skeleton fail because feasibility is only revealed mid-execution (contact, perception error), demanding replanning the paper doesn't address?
- [ ] Creative — what next: replace the supervised skeleton head with a learned scoring model usable for beam search or as a value function; or condition on goal *images* instead of symbols. Could the same "predict the skeleton, optimize once" recipe absorb learned skill-effect models so it adapts to new skills without re-collecting 30k scenes?
- [ ] Goal-driven (TAMP/manipulation): for my own pipeline, is the highest-leverage borrow the *sequence-level* feasibility label (vs. per-precondition), the *image-mask object encoding* for object-count invariance, or the *completeness-preserving* way the learned heuristic is bolted onto an exact planner? Which transfers to contact-rich or real-robot settings?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- 2026-06-05 — Ingested via `/read-paper`, **effort = HIGH**. Source read: `https://ar5iv.labs.arxiv.org/abs/2006.05398` (arXiv HTML `…/html/2006.05398` returns 404 for this 2020 paper; ar5iv served the full text with section anchors). Canonical: arXiv 2006.05398, RSS 2020 (Driess, Ha, Toussaint, Univ. Stuttgart / MPI-IS). A journal extension exists: "Learning to solve sequential physical reasoning problems from a scene image" (IJRR 2021).
- Related-work checked (HIGH effort): same authors' predecessor **"Deep Visual Heuristics: Learning Feasibility of Mixed-Integer Programs for Manipulation Planning"** (ICRA 2020) predicts *single-action / single-MIP* feasibility from images — this RSS paper's sequence-level prediction is the step beyond it, and its Section V-E single-step classifier baseline mirrors that idea. Also surveyed the later **PIGINet** (transformer plan-feasibility) and **"Learning to Predict Action Feasibility for TAMP in 3D Environments"** (ICRA 2023) as descendants in the learn-to-guide-TAMP line.
- Code: no public repository found (searched GitHub / author site `dannydriess.github.io`); `code:` omitted.
- Deep links to key claims:
  - Problem setup (LGP) + formulation — [#S3](https://ar5iv.org/abs/2006.05398#S3), [#S4](https://ar5iv.org/abs/2006.05398#S4)
  - Action-object-image (mask) encoding + CNN-GRU architecture — [#S4](https://ar5iv.org/abs/2006.05398#S4)
  - Sequence-feasibility labels & training data (25,736 scenes) — [#S5](https://ar5iv.org/abs/2006.05398#S5)
  - Speedups / generalization to >2 objects & cylinders — [#S5](https://ar5iv.org/abs/2006.05398#S5)
