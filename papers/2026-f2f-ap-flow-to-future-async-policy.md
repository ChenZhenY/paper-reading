---
title: "F2F-AP: Flow-to-Future Asynchronous Policy for Real-time Dynamic Manipulation"
short: "F2F-AP"
authors: [Haoyu Wei, Xiuwei Xu, Ziyang Cheng, Hang Yin, Angyuan Ma, Bingyao Yu]
year: 2026
venue: preprint
summary: "Compensates control latency in dynamic manipulation by predicting per-object motion to synthesize the future observation, then conditioning an asynchronous policy on it."
url: https://arxiv.org/abs/2604.02408
pdf: https://arxiv.org/pdf/2604.02408
html: https://arxiv.org/html/2604.02408v2
topics: [real-time-control, robotic-manipulation, diffusion-models, object-flow]
status: skimmed
rating:
related: [2025-real-time-chunking-action-flow-policies, 2026-unified-4d-world-action-modeling, 2026-flash-wam-distillation-world-action-models]
added: 2026-06-09
---

# F2F-AP: Flow-to-Future Asynchronous Policy for Real-time Dynamic Manipulation

## Key insights
Contribution: compensate for control latency in *dynamic* manipulation by feeding the policy a *synthesized* future observation instead of the stale current one. The [Flow2Future module](https://arxiv.org/html/2604.02408v2#S3.SS2) predicts per-object motion vectors (heatmap flow), renders them onto the current image to fabricate the observation the robot *will* face after Δ_total = Δ_obs+Δ_infer+Δ_controller, and conditions an asynchronous policy on that plus predicted future proprioception. A [flow-contrastive loss](https://arxiv.org/html/2604.02408v2#S2.SS2) aligns predicted-future and true-future visual features (temporal masking avoids penalizing near-identical adjacent frames). Insight: latency hurts most when objects *move*, so predict the object, not just smooth the action.

## Implementation & results
Object flow → rendered future frame + future proprioceptive state → policy; trained with a temporally-masked contrastive objective. On dynamic tasks ([§IV](https://arxiv.org/html/2604.02408v2#S4)): hammer handover 15/20 vs 10/20 (VLASH baseline), plus gains on pull-back-car interception (0.4s window), moving banana, quadruped carrot handover, and a stochastic rolling-bottle task where it dominates. Ablations ([Table I, §IV-E](https://arxiv.org/html/2604.02408v2#S4.T1)): removing contrastive loss → 10/20; no heatmap arch → 6/20 (flow predictor won't converge); no future proprioception → 5/20. A naive multi-frame variant (MF-UMI) degrades, arguing flow-based synthesis beats just stacking past frames.

## How this relates to what I've read
Its asynchronous execution descends directly from [[2025-real-time-chunking-action-flow-policies]] (RTC): F2F-AP cites RTC and argues inpainting/state-conditioning yields *smoother* motion but "cannot compensate for the delayed information" — i.e., RTC fixes chunk *seams*, F2F-AP fixes the *content* the chunk was computed against. Its future-prediction makes it a world-action-model cousin of [[2026-unified-4d-world-action-modeling]] and [[2026-flash-wam-distillation-world-action-models]], but it predicts a narrow, task-relevant *object flow* rather than a full 4D world. Rest of the DB is TAMP/robotics, LLM-scaling, and image-editing — no direct overlap.

## 🟡 Your take (open)
- [ ] Critical: does predicting the future actually *beat* a faster reactive policy here, or is the win just hiding a slow backbone? How far ahead can flow-to-future extrapolate before render error compounds, and is the full Δ_total latency budget (esp. the flow predictor's own inference cost) honestly accounted for in the headline numbers?
- [ ] Creative: what would you do next — does object-flow synthesis generalize beyond rigid single-object motion (deformables, multi-object, occlusion), and would learned flow + a real generative future-frame model (vs. rendering vectors) be the scalable version?
- [ ] WAM prompt: in fast dynamics the predicted future goes stale almost immediately — when the synthesized observation is already wrong by execution time, what keeps the asynchronous policy consistent rather than chasing a phantom? Is there any closed-loop correction, or is it open-loop trust in the flow?
- [ ] Goal-driven: for *your* manipulation agenda, is latency-compensation-via-prediction a primitive worth owning, or a patch that a better-co-designed perception/control stack (or higher control rate) would make moot?

## Q&A log
2026-06-09 — Ingested via /read-paper (effort med). Source: arXiv HTML v2 (https://arxiv.org/html/2604.02408v2) + abs page; both rendered. Code: none found (no repo/project page linked).

**AI reading notes (mine — not 'Your take'):**
- **Pros:** Clean, correct framing of the real bug — for moving objects the policy conditions on a *stale* world, not just a stale action, which RTC-style seam-smoothing can't touch. The ablations are unusually load-bearing: contrastive loss (10/20), heatmap arch (6/20), and future-proprioception (5/20) each independently tank performance, so the design isn't decorative. Beating the MF-UMI multi-frame baseline is the right control and supports "synthesize, don't stack."
- **Cons:** Predicting *object flow* is a narrow world model — likely brittle under occlusion, deformables, multi-object clutter, or non-smooth dynamics (the rolling-bottle "win" needs the absolute numbers, not just "dominates"). Rendering motion vectors onto the current frame fabricates pixels the policy then trusts; failure modes of a *wrong* synthesized future aren't characterized. Sample sizes are tiny (n=20), no variance/CIs, single-lab real-robot eval, no public code → hard to trust the deltas. "Asynchronous" latency budget is asserted, not measured end-to-end with the flow predictor's own cost.
- **How to improve (esp. WAM setting):** Report wall-clock Δ_obs/Δ_infer/Δ_controller *including* the flow predictor, and a latency-vs-success Pareto curve vs. a stripped reactive policy at higher control rate — that's the honest baseline. Add a horizon-sweep showing where prediction error overtakes the latency it saves. Quantify robustness to flow error (inject noise) and degrade gracefully to zero-flow. Longer-horizon version should swap vector-rendering for a learned generative future-frame model and close the loop (re-predict at execution time), connecting it to full 4D WAMs.
- **Unique challenge in the WAM setting:** Staleness-under-fast-dynamics is self-defeating: the faster the object, the more latency you must hide, but also the faster your predicted future decays — the regime where prediction is most needed is exactly where it's least reliable. A WAM here must be calibrated (know when its future is untrustworthy) and re-grounded mid-chunk, or asynchronous execution just commits confidently to an already-falsified world.
