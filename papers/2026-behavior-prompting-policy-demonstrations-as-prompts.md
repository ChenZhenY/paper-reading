---
title: "Behavior Prompting Policy: Demonstrations as Prompts for Manipulation"
short: "BPP"
authors: [Austin Patel, Ben Pekarek, Joel Enrique Castro Hernandez, Shuran Song]
year: 2026
venue: preprint
summary: "Conditions a diffusion manipulation policy on a downsampled demonstration pooled into per-chunk tokens, so a single in-context demo specifies unseen tasks at test time."
url: https://arxiv.org/abs/2606.30457
pdf: https://arxiv.org/pdf/2606.30457
html: https://arxiv.org/html/2606.30457
code: https://github.com/real-stanford/behavior_prompting
topics: [robotic-manipulation, diffusion-models, in-context-learning]
status: skimmed
rating:
related: [2026-pi-0-7-steerable-generalist-robot-model, 2025-sail-faster-than-demonstration-imitation]
added: 2026-07-09
---

# Behavior Prompting Policy: Demonstrations as Prompts for Manipulation

## Key insights
Can a single demonstration act as a *prompt* — specifying an unseen manipulation task at test time, no fine-tuning, no language? BPP conditions a diffusion policy on the demo as an in-context exemplar. Two non-obvious moves: (1) an encoding **asymmetry** — downsample observations/proprioception to ~1 Hz but keep actions full-resolution, then attention-pool each chunk's {o,q,a} into one token ([§3.3](https://arxiv.org/html/2606.30457#S3.SS3)), compressing the prompt while preserving fine motor detail; (2) the empirical law that **task diversity, not demos-per-task, drives prompting** — for a fixed demo budget, few demos × many tasks beats many demos × few tasks ([§4.1](https://arxiv.org/html/2606.30457#S4.SS1)).

## Implementation & results
Base decoder is **Diffusion Policy** (CNN + FiLM, Chi et al.); the prompt encoder turns the pooled chunk tokens into context concatenated with the current obs + diffusion timestep before denoising. Demos come from **iPhUMI** — a handheld UMI gripper with an iPhone 15 Pro running on-device ARKit SLAM (skips environment mapping), streaming prompts wirelessly at test time. Benchmarks: **DrawAnything** (continuous drawing) — unseen sim, 80.7% error-reduction vs Goal-Image, 33.3% vs ICRT ([§4.1](https://arxiv.org/html/2606.30457#S4.SS1)); **LIBERO-Gen** Combination/Chain — beats language + goal-image baselines and rivals π₀.₅ on novel pick-place combinations and two-step primitive chaining.

## How this relates to what I've read
Classify it as **new-idea + implementation**: in-context learning (demonstrations-as-prompts) for manipulation, plus the tokenization that makes it fit and the task-diversity scaling claim. Tightest tie is [[2026-pi-0-7-steerable-generalist-robot-model]] — same underlying move (make a diffusion/flow policy *steerable* via richer conditioning), but π₀.₇ steers with language + subgoal *images* (specifying *what/how*), while BPP steers with a whole *demonstration trajectory* — which is what lets it name tasks language can't (an arbitrary drawing). Where π₀.₇'s data lever is human metadata labeling, BPP's is task *count*. Against [[2025-sail-faster-than-demonstration-imitation]]: both are retraining-free test-time knobs on a cloned IL policy, but orthogonal axes — SAIL re-times *execution*, BPP re-specifies the *task*. Note the "test-time" here is in-context conditioning, **not** gradient-based TTT. Closest prior work — ICRT (in-context robot transformer), the beaten baseline — isn't yet in the DB; this is the first `in-context-learning` note.

## 🟡 Your take (open)
- [ ] Critical (retrieval vs acquisition): §5 concedes BPP can't adapt to *new action primitives* from one prompt, and low-diversity collapses the prompt into an "indirect task ID." Is behavior-prompting then in-context *retrieval/identification* of seen skills, not in-context *acquisition*? If so, the task-diversity law is really a test-*coverage* story — does that deflate how impressive the "generalization to unseen tasks" is?
- [ ] Critical / Sutton (does the tokenization scale?): the encoding asymmetry (obs/proprio→1 Hz, actions full-res, attention-pool per chunk) is hand-designed. Is the pooling a real inductive bias, or a compute crutch a bigger model with a longer context window would beat by just ingesting the raw demo?
- [ ] Critical (does the benchmark flatter it?): DrawAnything is low-dimensional, continuous, self-similar — *dense continuous subgoals*, exactly what per-chunk attention-pooling captures. Is drawing a uniquely favorable domain for demonstration-prompting, or does the win transfer to discrete, compositional manipulation?
- [ ] Creative (scaling law for in-context imitation): "diversity > demos/task" is a data-allocation tradeoff. Is there a Chinchilla-style law ([[2022-training-compute-optimal-chinchilla]]) trading #tasks × demos/task × policy size for in-context imitation — and what's the next experiment to pin it?
- [ ] Goal-driven / composes-with-your-work: prompt at demo speed, then execute faster via [[2025-sail-faster-than-demonstration-imitation]] — do prompt-following and re-timing compose, or does re-timing break the dense-subgoal following the attention maps rely on? And for the systems *you* build, is a fresh single demo the right task-specification API vs language or goal images?

## Q&A log
2026-07-09 — Ingested via /read-paper (effort med). Source: project page behavior-prompting.github.io + arXiv abs/HTML (2606.30457) for section anchors. Code repo github.com/real-stanford/behavior_prompting noted (README not fetched at med). Mechanism confirmed from §3.3 (downsample obs/proprio to ~1 Hz, keep actions full-res, attention-pool {o,q,a} per chunk into one token); DrawAnything 80.7%/33.3% and the diversity law from §4.1; base decoder = Diffusion Policy (CNN+FiLM).

**AI reading notes (mine — not 'Your take'):**
- **Pros:** A crisp, general idea (a demonstration is a prompt) with a clean mechanism and a genuinely useful empirical claim — task *diversity* beats demos-per-task under a fixed budget, which is actionable for data collection. Beats language/goal-image on tasks language struggles to name (arbitrary drawings). iPhUMI (ARKit SLAM, no mapping) is a real friction-reducer for both training data and test-time prompts.
- **Cons:** The strongest results are on drawing — a domain whose dense continuous subgoals are tailor-made for the method; compositional-manipulation evidence (LIBERO-Gen) is thinner. §5's own admissions (no new primitives from one prompt; low-diversity → indirect task ID; prompt & deploy share the environment) point at task *identification*, not *acquisition*. Diversity-hungry: the capability needs many training tasks, which is its own labor bottleneck (Sutton).
- **How to improve:** Test cross-environment prompting (demo in env A, deploy in env B) to separate task-following from scene-matching. Ablate the pooling against a long-context raw-demo baseline to show the tokenization earns its keep. Chain with a predictive world model to *verify* the demo is being followed rather than pattern-matched.
