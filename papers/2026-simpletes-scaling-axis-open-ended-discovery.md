---
title: "SimpleTES: A New Scaling Axis for Open-ended Discovery"
short: SimpleTES
authors: [Haotian Ye, Haowei Lin]
year: 2026
venue: blog
summary: Decomposes test-time search for open-ended discovery into three scalable knobs — parallel chains, sequential refinement, local best-of-K selection — a scaling axis beyond model size.
url: https://haotianye.com/blog/simpletes/
topics: [llm, scaling-laws, test-time-scaling, open-ended-discovery]
status: skimmed
rating:
related: [2022-training-compute-optimal-chinchilla, 2025-overtrained-language-models-harder-finetune]
added: 2026-07-09
---

# SimpleTES: A New Scaling Axis for Open-ended Discovery

## Key insights
**Contribution:** find the minimal structure that lets test-time *search* — not model size, not chain-of-thought length — scale for open-ended discovery, a proposed *third* scaling axis. The whole search collapses to three scalar knobs: **C** parallel chains that race, **L** sequential refinement steps per chain, **K** local candidates per step scored by an evaluator **V** and greedily kept; budget ≈ C·L·K. Non-obvious moves: *homogeneous racing chains beat role-divided multi-agent systems*; a context composer **Φ** compresses history to avoid a "Matthew effect" where salient examples dominate; and apparent test-time-*training* gains (TTT-Discover) are recast as merely under-scaled search.

## Implementation & results
A propose–evaluate–refine loop: generator proposes, evaluator **V** scores, best-of-**K** commits locally, chains refine **L** steps and race **C**-wide. **Φ** compresses prior attempts (incl. low-scoring "stepping stones") into a finite context; reward fine-tuning reweights whole trajectories by *final* outcome, not per-attempt score. With only open-source **gpt-oss-120b** (5.1B activated): SOTA on **20/21** open-ended problems in six domains. Erdős min-overlap **0.380868** (beats AlphaEvolve, best human); TriMul H100 kernel **1.122 ms** (beats top-5 humans); quantum compile −24.5% SWAP / −33.2% time; Lasso **2.17×** over glmnet; matches TTT-Discover with *no* training.

## How this relates to what I've read
**Classify:** part *new idea* (a search-scaling *axis* + its minimal structure), part *unification* (folds best-of-N sampling, evolutionary parallel search, and sequential self-refine into one C·L·K frame with an evaluator). The DB is essentially **empty here** — nothing on LLM test-time search, LLM agents, or open-ended discovery. Nearest kin are *pretraining*-scaling notes, and the contrast is the point: [[2022-training-compute-optimal-chinchilla]] allocates a *training* compute budget across params vs. tokens; [[2025-overtrained-language-models-harder-finetune]] shows more pretraining can *hurt* downstream. SimpleTES moves the scaling knob to **test time** and to a **search** budget — its "weak model + scaled loop beats strong model alone" reads almost as a dual of Chinchilla's "don't overspend on model size." Note a phrase collision: [[2026-test-time-gradient-guidance-flow-policies-rl]] (QGF) is also "test-time" but means gradient-guiding a flow policy in RL — different mechanism, not search. On labels: the piece explicitly defines itself *against* agentic role-division (homogeneous racing chains, not a division of labor), which cuts against an `agentic` tag.

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Is "open-ended" oversold?** C·L·K only works with a cheap, trustworthy scalar evaluator **V**. Every headline task (Erdős overlap, kernel latency, SWAP count, solver speed) *has a known metric* — so is this really open-ended *discovery*, or fast search against a verifier? For how many problems you care about does a reliable **V** actually exist?
- [ ] **New axis, or repackaging?** Best-of-N + evolutionary parallel search + sequential refine already exist. What in the results convinces you C·L·K is a genuine third *axis* with clean scaling — vs. three known tricks with a budget label? Do the curves look like power laws or do they saturate?
- [ ] **The TTT-Discover claim.** They argue test-time-*training* gains are "just under-scaled search." What single experiment would cleanly separate a training effect from a search-budget effect — and do you buy the reframing, or is it convenient?
- [ ] **Transfer to your world (Schulman).** Is there an evaluator-driven analog for discovering *controllers / skills / motion plans*, where **V** = sim-rollout reward — e.g. SimpleTES as a search layer over learned skill-effect models like [[2022-search-based-task-planning-learned-skill-effect]]? Is the missing-fast-evaluator problem worse in robotics than in code/math?
- [ ] **Labeling call (your question).** `llm` + `scaling-laws` + `test-time-scaling` fit cleanly. Given the anti-role-division stance, do you want `agentic` too (it *is* an autonomous LLM-in-a-loop), or does that mislabel it? Your call — I left it off.

## Q&A log
- **2026-07-09** — Ingested via `/read-paper` at **med** effort from the blog (haotianye.com/blog/simpletes/, Ye & Lin, Jun 2026). No arXiv/PDF/code link resolved — extraction is from the blog only; numbers (0.380868, 1.122 ms, 20/21, 2.17×, −24.5%/−33.2%) are as quoted there, unverified against a paper. Deep-link anchors unavailable (blog, not arXiv HTML).
- **User's framing question** — "desired properties" and "3 axes": captured in Key insights. *Properties* the structure should have: **Simple** (few analyzable variables), **Effective** (scaled loop + weak model > strong model alone), **Efficient** (cheap to scale). *Axes*: **C** parallel exploration, **L** sequential refinement, **K** local selection.
