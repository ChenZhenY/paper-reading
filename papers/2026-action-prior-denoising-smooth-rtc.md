---
title: "Action-Prior Denoising for Smooth Real-Time Chunking"
short: "Soft RTC"
authors: [Dongyang Liu, Zhaowen Zheng, Yu Sun, Longxu Zhang, Yixuan Liu, Hao Wan]
year: 2026
venue: preprint
summary: "Replaces RTC's binary prefix mask with continuous per-token prior weights baked in at training, smoothing chunk boundaries with no deployment-time guidance."
url: https://arxiv.org/abs/2605.25537
pdf: https://arxiv.org/pdf/2605.25537
html: https://arxiv.org/html/2605.25537
topics: [real-time-control, robotic-manipulation, diffusion-models]
status: skimmed
rating:
related: [2025-real-time-chunking-action-flow-policies]
added: 2026-06-09
---

# Action-Prior Denoising for Smooth Real-Time Chunking

## Key insights
"Soft RTC": replace RTC's *binary* prefix mask with a continuum of per-token prior weights ωⱼ∈[0,1], baked in at **training** time, to smooth chunk-boundary jerk ([abs](https://arxiv.org/abs/2605.25537)). The non-obvious claim: RTC's mask under-models async execution — committed prefix tokens are fixed and everything after is treated as *fully free*, but the near-overlap actions are editable yet *should stay close to the previous plan*. So they denoise those tokens from a partially-prior-informed state instead of pure noise, giving three regions — committed prefix / soft-conditioning window / free tail ([S4.SS1](https://arxiv.org/html/2605.25537v1#S4.SS1)). Unlike RTC, it needs **no** deployment-time guidance (a lightweight token-blend at inference instead).

## Implementation & results
Training: corrupt soft-overlap tokens as `xᵒ[j]=τⱼᵒ·Aₜ[j]+(1−τⱼᵒ)·ϵ[j]`, the prior weight controlling injected information; inference blends the aligned previous chunk token-wise ([S4.SS1](https://arxiv.org/html/2605.25537v1#S4.SS1)). Kinetix (12 levels): Soft RTC (N=2) cuts high-delay jerk 2.416→2.185 (**9.6%**) but solve drops 0.815→0.781; N=1 nearly matches Hard on solve (0.809) with little smoothing ([Table I](https://arxiv.org/html/2605.25537v1#S6.T1)). Training-time variants run ~1.05× naive vs **2.6–2.7×** for inference-time RTC. Real sorting (10 eps): 8/10 vs Hard's 9/10, throughput 5.21 vs 5.07/min, **−49.7%** mean commanded 2nd finite-difference ([Table II](https://arxiv.org/html/2605.25537v1#S6.T2)).

## How this relates to what I've read
A **direct, incremental** extension of [[2025-real-time-chunking-action-flow-policies]] — explicitly a delta on RTC's freeze-and-inpaint formulation. RTC contributed two things: the async-as-inpainting reframing *and* a training-time variant that avoids deployment guidance; this paper keeps both and only **softens the mask** (binary → graded ω), so the conceptual novelty is narrow. Same async-execution family as the world-action-model / flow-to-future papers, but those roll out *futures*; this stays on the action stream. Note RTC's own soft-masking ([Eq. 5](https://arxiv.org/html/2506.07339#S3.SS2)) already decays weight across the overlap at *inference* — the genuine new bit here is pushing that graded conditioning into *training*. Rest of DB (TAMP, LLM-scaling, image-editing) is not adjacent.

## 🟡 Your take (open)
- [ ] Critical: is this a real advance or a tuning knob? The smoothness win is modest (sim jerk −9.6%, and it *costs* ~3 pts solve; real-robot −49.7% finite-diff but −1/10 success) and the offset sweep shows windows over-regularize fast (L=2: jerk −14% but solve 0.732→0.486, [S6](https://arxiv.org/html/2605.25537v1#S6.F4)). On which tasks does the prior *hurt*, and is "stay close to the previous plan" just a bias toward stale actions dressed as smoothness?
- [ ] Creative: what would you do next — could ω be learned / observation-conditional (shrink under surprise) rather than a delay-scaled schedule, and does graded-prior-at-training generalize past VLAs?
- [ ] World-action-model: an action prior smooths the *action* stream — is there an analogous "world prior" to smooth the *predicted-observation* stream in a WAM, and would it genuinely help or just **hide drift** (make a diverging rollout look continuous)?
- [ ] Goal-driven: for the manipulation capability you care about, is boundary-jerk the bottleneck worth a measurable success hit — or is reactivity/perception latency the thing, leaving this an aesthetic fix?

## Q&A log
2026-06-09 — Ingested via /read-paper (effort med). Source: fetched arXiv abs (title/authors confirmed: Liu, Zheng, Sun, L. Zhang, Y. Liu, Wan; cs.RO preprint, 25 May 2026) + HTML https://arxiv.org/html/2605.25537v1 (renders; used S4 + Table I/II + Fig. 4 anchors). Code: none found (no repo/project page in abs or paper).

**AI reading notes (mine — not 'Your take'):**
- **Pros:** Clean diagnosis of a real gap in RTC — the binary mask *is* a crude model of overlap (near-future tokens "editable but should stay close" is a fair observation). Staying **training-time** is the right call per the Bitter Lesson: it inherits RTC's 2.6× runtime win over inference-time guidance instead of re-adding deployment cost. Honest reporting — they show the success/smoothness frontier and the over-regularization cliff rather than cherry-picking jerk.
- **Cons:** The delta is small and not free. RTC *already* soft-masks the overlap at inference (Eq. 5); "move the graded weight into training" is a narrow conceptual step, not a new mechanism. Headline smoothness (sim −9.6% jerk) buys a ~3-pt solve drop and −1/10 real success; the N=1 config that preserves success barely smooths. Single real task (sorting, 10 eps), one base policy, Kinetix is 2D/low-dim — thin evidence for a method whose whole pitch is a fidelity-vs-smoothness tradeoff. No test that the prior helps under *within-chunk distribution shift*, exactly where staying-close-to-the-previous-plan should backfire.
- **How to improve (esp. world-action-model setting):** Make ω observation-conditional — contract the soft window when the latest frame disagrees with the prefix's implied prediction, recovering reactive re-planning under surprise instead of a fixed delay-scaled schedule. In a WAM, the analogue is dangerous: a graded "world prior" that denoises predicted observations toward the previous rollout would smooth the obs stream but **mask drift** precisely when you need to detect it — so any world-prior must be *gated on predicted≈observed* and used only to smooth, never to extend, the rollout.
- **Unique challenge in the WAM setting:** The asymmetry RTC sidesteps is sharper here. A committed action prefix is ground truth (self-fulfilling); a predicted-observation prefix is a hallucination that compounds error. Softening the action prior trades a little fidelity for smoothness safely because the actions are real; softening a *world* prior trades nothing real — it just makes a model-biased rollout look continuous, decohering from reality faster than committed actions do. So "graded prior" is benign on actions and treacherous on observations.
