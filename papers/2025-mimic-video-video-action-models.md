---
title: "mimic-video: Video-Action Models for Generalizable Robot Control Beyond VLAs"
short: "mimic-video"
authors: [Jonas Pai, Liam Achenbach, Victoriano Montesinos, Benedek Forrai, Oier Mees, Elvis Nava]
year: 2025
venue: preprint
summary: "Conditions a flow-matching action decoder on intermediate features of a frozen, noise-conditioned Cosmos video DiT, shrinking action learning to sample-efficient inverse dynamics."
url: https://arxiv.org/abs/2512.15692
pdf: https://arxiv.org/pdf/2512.15692
html: https://arxiv.org/html/2512.15692v2
code: https://github.com/mimic-video/mimic-video
topics: [robotic-manipulation, diffusion-models, world-models]
status: skimmed
rating:
related: [2026-dit4dit-jointly-modeling-video-actions, 2026-flash-wam-distillation-world-action-models, 2026-unified-4d-world-action-modeling, 2026-zero-wam-in-context-world-action-modeling]
added: 2026-09-01
---

# mimic-video: Video-Action Models for Generalizable Robot Control Beyond VLAs

## Key insights
Does a video prior pay off without generating video at deploy — or training the backbone on actions at all? Freeze a LoRA-adapted Cosmos-Predict2-2B (video-only finetune), cross-attend a small flow-matching action decoder to its layer-19 hidden states over noised future latents, video and action flow times decoupled ([§IV-B](https://arxiv.org/html/2512.15692v2#S4.SS2)). Surprise: policy success peaks at τ_v=1 — pure noise, one backbone pass — though action-reconstruction MSE bottoms at τ_v≈0.4; near τ_v=0 layers approach identity and features collapse into pixels ([App. E](https://arxiv.org/html/2512.15692v2#A0.SS5)). Oracle: on ground-truth future latents the decoder is near-perfect even without robot finetuning — "control effectively reduces to visual prediction" ([§III](https://arxiv.org/html/2512.15692v2#S3)).

## Implementation & results
Two stages, disjoint parameters: LoRA-finetune the video DiT on ~200h robot video (no actions); freeze it; train the decoder (cross-attn to h^τv, AdaLN on both flow times, proprio-token masking) on features of ground-truth futures ([Alg. 2](https://arxiv.org/html/2512.15692v2#alg2)). SIMPLER-Bridge 46.9% from scratch, 56.3 with per-task τ_v tuning, vs their π₀.₅-style VLA's 35.4 ([Table I](https://arxiv.org/html/2512.15692v2#S5.T1)); LIBERO 93.9 (OpenVLA-OFT still 96.9). Real bimanual Franka + 16-DoF mimic hands: 72/93% from a single workspace camera vs DiT-Block's 42.6/74.1 *with* wrist cams ([Table III](https://arxiv.org/html/2512.15692v2#S5.T3)). Matches the VLA with 10% of action data; 1 episode/task → 77% LIBERO ([§V-B](https://arxiv.org/html/2512.15692v2#S5.SS2)). No latency numbers anywhere.

## How this relates to what I've read
Joins the WAM cluster at the opposite *design pole*: [[2026-flash-wam-distillation-world-action-models]], [[2026-unified-4d-world-action-modeling]] and [[2026-zero-wam-in-context-world-action-modeling]] jointly denoise video+action in one model and then fight the world branch's deploy cost (distillation, async schedules); mimic-video never generates at deploy — the video model is a frozen feature extractor and τ_v=1 makes "imagination" one forward pass. That empirically answers Flash-WAM's open take-prompt (drop the video modality at deploy, keep the speedup?): largely yes. Built on by [[2026-dit4dit-jointly-modeling-video-actions]], which unfreezes and jointly trains the pair — see that note's Q&A for the three-way contrast with DreamZero.

## 🟡 Your take (open)
- [ ] Critical (baselines): the 10×/2× headline is vs their own from-scratch π₀.₅-style PaliGemma VLA — no real π₀/GR00T checkpoints, OpenVLA-OFT still wins LIBERO (96.9 vs 93.9), and the 200h video corpus + LoRA finetune is excluded from the efficiency accounting. What comparison would convince you the *paradigm* (VAM > VLA), not the budget allocation, does the work?
- [ ] Critical (mechanism): at the best setting τ_v=1 the backbone only ever sees pure noise — no partial denoising happens. Is this a world model or a dynamics-shaped visual encoder? What experiment separates "dynamics prior" from "good video-pretrained features" (e.g. temporally-shuffled pretraining)?
- [ ] Creative: τ_v as an inference-time knob ("how much imagination") bought +9.4 pts on SIMPLER when tuned per task. What else becomes tunable at deploy — layer k per task phase, τ_v scheduled within a chunk? What would you do next from here?
- [ ] Goal-driven (WAM agenda): this is the cascaded/frozen pole; DreamZero is the joint 14B autoregressive pole (7 Hz closed-loop, zero-shot claims). For your own stack — Cosmos is in-house — which pole do you bet on, and what single experiment would settle it?

## Q&A log
2026-09-01 — Ingested via /read-paper (effort ~high) alongside [[2026-dit4dit-jointly-modeling-video-actions]] at the user's request. Source: arXiv HTML v2 read in full by extraction subagent; no code repo (project page only). Three-way comparison vs DiT4DiT and DreamZero recorded in the DiT4DiT note's Q&A log.

**Q: Is τ_v passed to the action expert, and how?** (2026-09-01)
Yes, explicitly: every decoder layer's AdaLN is modulated by a low-rank bilinear-affine encoding of the *pair* (τ_v, τ_a) ([§IV-D](https://arxiv.org/html/2512.15692v2#S4.SS4)). Since training noises ground-truth future latents to sampled τ_v, the decoder learns a family of policies indexed by τ_v — low τ_v features carry real future, τ_v=1 features are prior-only — which is what makes τ_v a legal inference-time knob (per-task tuning, +9.4 SIMPLER). Contrast [[2026-dit4dit-jointly-modeling-video-actions]]: its τ_f never enters the action DiT; see that note's Q&A.

**Q: Code-level mechanics (official repo).** (2026-09-01)
Official code exists: github.com/mimic-video/mimic-video (Cosmos-Predict2 fork; checkpoints on HF). Key deltas vs paper text: hidden-grab layer is **20** in config (`xattn_layer_idxs=[20]`, paper says 19). Train: GT future latents noised at EDM σ_v (`draw_video_sigma`, +5% log-uniform σ∈[200,1e5] "pure-noise" mix), past frames swapped clean via FRAME_REPLACE at σ_cond; one frozen video forward `return_only_hidden_states_up_to=k`. (τ_v, τ_a) enter the decoder via `PairTimestepEmbedding` — rank-R bilinear (CP) z=(Bφ_a+b)⊙(Cφ_v+c)−b⊙c → shared AdaLN-LoRA added to per-branch shift/scale/gate (zero-init); video σ squashed σ/(1+σ) before embedding. Obs token: dropout 0.2 → learned mask token, pinned at t=1e-3. Actions: Beta(1.5,1) τ_a, target ε−x₀, 10-step Euler. lucidrains/mimic-video is unofficial and deviates (layer 19, concat-MLP time embed instead of bilinear, many extra components).
