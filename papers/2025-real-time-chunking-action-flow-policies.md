---
title: "Real-Time Execution of Action Chunking Flow Policies"
short: "RTC"
authors: [Kevin Black, Manuel Y. Galliker, Sergey Levine]
year: 2025
venue: NeurIPS 2025
summary: "Runs slow flow/diffusion VLAs in real time by inpainting the next action chunk while executing the current, freezing actions that run during inference latency."
url: https://arxiv.org/abs/2506.07339
pdf: https://arxiv.org/pdf/2506.07339
html: https://arxiv.org/html/2506.07339
code: https://pi.website/research/real_time_chunking
topics: [real-time-control, robotic-manipulation, diffusion-models]
status: skimmed
rating:
related: [2025-sail-faster-than-demonstration-imitation, 2026-realtime-vla-v2-fast-smooth-accurate, 2026-action-prior-denoising-smooth-rtc, 2026-f2f-ap-flow-to-future-async-policy, 2026-flash-wam-distillation-world-action-models, 2026-unified-4d-world-action-modeling, 2026-pi-0-7-steerable-generalist-robot-model]
added: 2026-06-09
---

# Real-Time Execution of Action Chunking Flow Policies

## Key insights
Can a slow diffusion/flow VLA run *in real time* without retraining? RTC says: stop pausing at chunk boundaries — generate the next chunk *while* executing the current one, and treat the overlap as [inpainting](https://arxiv.org/html/2506.07339#S3). The non-obvious move is reframing async control as a conditional-generation problem: actions that will *definitely* execute during inference latency `d` are **frozen** (hard constraint), and the rest are **inpainted** to stay consistent with them ([S3.SS1](https://arxiv.org/html/2506.07339#S3.SS1)). This dissolves the latency-vs-smoothness tradeoff that forces a choice between long chunks (stale) and short chunks (jerky re-plans). Training-free; drops onto any pretrained flow policy.

## Implementation & results
Freeze the first `d` actions; inpaint the suffix via ΠiGDM-style guidance — a gradient correction to the velocity field pulling the denoised estimate toward frozen targets ([Eq. 2](https://arxiv.org/html/2506.07339#S3.SS1)). **Soft masking** ([Eq. 5](https://arxiv.org/html/2506.07339#S3.SS2)) decays weight exponentially across the overlap so continuity is enforced without hard-clamping the boundary. 12 dynamic Kinetix tasks (2048 rollouts/pt): RTC beats naive-async, BID, temporal-ensembling at all delays `d=0–4`, gap widening with `d` ([Fig. 5](https://arxiv.org/html/2506.07339#S4.SS1)). 6 real bimanual tasks (480 episodes): top throughput at every delay; **unchanged under +100/+200ms injected latency** while TE protective-stops; lights a match past 300ms delay ([S4.SS2](https://arxiv.org/html/2506.07339#S4.SS2)).

## How this relates to what I've read
This is the **hub** of the current real-time-VLA batch — the seed that later work extends. [[2026-action-prior-denoising-smooth-rtc]] swaps RTC's freeze-and-inpaint constraint for an action-prior over the denoising trajectory (same async-smoothness goal, different mechanism); [[2026-f2f-ap-flow-to-future-async-policy]] and the world-action-model papers push the idea from inpainting *actions* to rolling out *futures* asynchronously. Sibling-problem to [[2025-sail-faster-than-demonstration-imitation]] (speed up imitation execution) and [[2026-realtime-vla-v2-fast-smooth-accurate]] (the fast/smooth/accurate trilemma), which attack latency from the model/decoding side rather than at the chunk boundary. The rest of the DB — TAMP, LLM-scaling, one image-editing note ([[2026-chordedit-one-step-low-energy-transport]], which also uses flow/transport inpainting in a non-robotics setting) — is not adjacent.

## 🟡 Your take (open)
- [ ] Critical: is this genuinely "real-time," or latency-*hiding* that quietly assumes the frozen prefix + recent observation make the suffix predictable? When the scene changes within the chunk, how far does inpainting-the-suffix diverge from a fresh re-plan — and does the soft mask just bias you toward a stale plan rather than reacting?
- [ ] Critical/scaling: the win widens with delay `d` on these tasks — does it hold as horizons lengthen and dynamics speed up (where the frozen prefix is a larger fraction of a fast-changing world), or is there a regime where freezing actively hurts?
- [ ] Creative: what would you do next — could the freeze/inpaint mask be *learned* or made observation-conditional, and does the idea generalize beyond VLAs (any high-latency sequential generator under a real-time deadline)?
- [x] 🟢 World-action-model: RTC freezes/inpaints ACTIONS; a world-action model also rolls out future OBSERVATIONS. Can you "inpaint" a partially-executed world rollout consistently, or does the predicted world drift from reality faster than committed actions do — making the action-only constraint the safe part and the observation rollout the liability?
  - **Human (2026-06-09):** Unsolved. *"We can use state as action only if you have a perfect tracking controller and don't worry about the contact effect."* → an action is a *command you own* (freezable); a predicted state is a *contact-mediated consequence you don't* (commanded ≠ achieved once contact / tracking error enter), so it can only ever be a corrected belief, never a frozen commitment.
- [ ] Goal-driven: for the manipulation capability you care about, is boundary-jerk actually your bottleneck, or is it the model's reactivity/perception latency — i.e., does RTC buy you the thing you need, or buy smoothness you don't?

## Q&A log
2026-06-09 — Ingested via /read-paper (effort med). Source: fetched arXiv abs (title/authors/venue confirmed: Black, Galliker, Levine; NeurIPS 2025) + HTML https://arxiv.org/html/2506.07339 (renders; used for S3/S4 + Eq./Fig. anchors). Code: simulated-benchmark code in supplement (Sec. A.6); real-robot runtime not released; project page https://pi.website/research/real_time_chunking.

**AI reading notes (mine — not 'Your take'):**
- **Pros:** Training-free and model-agnostic — drops onto any pretrained flow/diffusion VLA, so the cost/benefit is unusually clean. The reframing (async control = inpainting) is the kind of general, scalable idea Sutton would like: it doesn't add task-specific machinery, it removes a structural pause. Honest, hard baselines (BID, temporal ensembling) and a real robustness knob — *injected* latency — rather than only reporting nominal speed. The frozen-prefix = hard guarantee is a genuinely useful safety property (no action is silently overwritten mid-execution).
- **Cons:** "Real-time" is doing rhetorical work — it hides latency, it doesn't reduce model compute; the suffix is only as good as the assumption that the near future is inpaint-able from the frozen prefix. Soft-mask decay rate and guidance weight β are hyperparameters whose sensitivity is under-stressed. Kinetix is low-dimensional/2D; the 6 real tasks are few-trial (10 each). No clean ablation isolating "freeze" vs "inpaint" vs "soft mask" contributions to the gain. Adversarial/distribution-shift-within-chunk cases (the regime where re-planning *should* beat inpainting) aren't probed.
- **How to improve (esp. world-action-model setting):** Make the mask observation-conditional — shrink the frozen/guided region when the latest frame disagrees with the prefix's implied prediction, recovering re-plan behavior under surprise. In a WAM, co-inpaint a short predicted observation rollout alongside actions and *gate* the action guidance on world-rollout consistency (trust the inpainted suffix only while predicted ≈ observed), giving a principled fallback to fresh planning.
- **Unique challenge in the WAM setting:** Actions are self-fulfilling (you execute them, so the frozen prefix is ground truth); predicted observations are not — they compound error and decohere from reality faster than committed actions do. So naive "inpaint the world like you inpaint actions" inherits model bias precisely when you most need to react; the asymmetry between a *committed* action prefix and a *hallucinated* observation prefix is the core difficulty RTC's action-only formulation sidesteps.
