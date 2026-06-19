---
title: "SAIL: Faster-than-Demonstration Execution of Imitation Learning Policies"
short: "SAIL"
authors: [Nadun Ranawaka Arachchige, Zhenyang Chen, Wonsuhk Jung, Woo Chul Shin, Rohan Bansal, Pierre Barroso]
year: 2025
venue: CoRL 2025
summary: "Runs imitation policies faster than their demonstrations without retraining — separate spatial intent from the demo timeline, then re-time, handling the dynamics shift speed induces."
url: https://arxiv.org/abs/2506.11948
pdf: https://arxiv.org/pdf/2506.11948
topics: [real-time-control, robotic-manipulation]
status: skimmed
rating:
related: [2025-real-time-chunking-action-flow-policies, 2026-realtime-vla-v2-fast-smooth-accurate]
added: 2026-06-09
---

# SAIL: Faster-than-Demonstration Execution of Imitation Learning Policies

## Key insights
Can a visuomotor IL policy run *faster than the demos it was cloned from* without retraining or losing success? SAIL says yes, by treating speed-up as a deployment-time control problem rather than a data one. The non-obvious move: separate the policy's *spatial intent* from the demo's *timeline*, then re-time aggressively. Faster execution induces two coupled failures the paper names explicitly ([S3](https://ar5iv.labs.arxiv.org/abs/2506.11948#S3)) — altered closed-loop dynamics and state-action distribution shift — and a third subtle one: the policy's implicit assumption that the *commanded* pose equals the *reached* pose, which only holds at slow speed.

## Implementation & results
Four coupled parts ([S4](https://ar5iv.labs.arxiv.org/abs/2506.11948#S4)): (1) error-adaptive guidance for consistency-preserving, jerk-free inference at speed; (2) predicting *reached* (controller-invariant) poses + high-fidelity tracking; (3) adaptive speed modulation throttling by local motion complexity; (4) action scheduling to absorb sensing/compute latency. Up to **4× sim / 3.2× real**, 12 tasks (7 real + 5 sim), 2 real platforms (Franka, bimanual UR5). Key ablation ([S5.1](https://ar5iv.labs.arxiv.org/abs/2506.11948#S5.SS1)): dropping the reached-pose target collapses Square success ~55%, marking controller-invariance as the load-bearing component, not the inference smoothing.

## How this relates to what I've read
Same real-time-execution problem as [[2025-real-time-chunking-action-flow-policies]], but the opposite knob: RTC *hides* inference latency for chunked flow policies so the robot keeps moving at demo speed; SAIL *re-times the whole trajectory faster than the demos*, taking latency as just one of four constraints rather than the central one. [[2026-realtime-vla-v2-fast-smooth-accurate]] is the systems-engineering cousin (fast/smooth/accurate VLA serving) — orthogonal mechanism, shared "smoothness at speed" objective. Rest of the DB (TAMP, LLM-scaling, one image-editing note) is non-adjacent.

## 🟡 Your take (open)
- [ ] Where does the 4×/3.2× ceiling *actually* come from — robot/contact dynamics, perception+control latency, or the policy leaving its training manifold? The ablation pins success on controller-invariance, not on the inference smoothing; does that mean the binding constraint is *tracking*, not *distribution shift* — and does the consistency-preserving inference assumption quietly break once speed modulation stops being able to slow down (high-complexity segments that are *also* fast in the demo)?
- [ ] Creative / generalization: the four components are tuned for chunked action policies — what would you do next to carry "faster-than-demo" to flow/diffusion VLAs, and is adaptive speed modulation even well-defined when a VLA's "motion complexity" is entangled with language conditioning?
- [x] 🟢 World-action-model prompt *(withdrawn as posed — anachronistic)*: **Human (2026-06-09):** at SAIL's time WAMs weren't a thing yet; SAIL re-times *executed* trajectories, not *imagined* ones, so the question doesn't apply to this paper. (The live version — must a WAM re-time its world rollout when you speed up execution? — belongs to [[2026-unified-4d-world-action-modeling]] / [[2026-flash-wam-distillation-world-action-models]].) Worth noting SAIL already nails *half* of the action/observation asymmetry: its **commanded ≠ reached** pose component is the imperfect-tracking case; **contact** is the half its quasi-static eval doesn't stress, and the half that makes state-commitment in a WAM impossible.
- [ ] Goal-driven: how does faster-than-demo execution bear on *your* research agenda — is throughput the right objective, or is it a proxy you'd trade for something else (sample efficiency, contact safety, transferable world models)?

## Q&A log
2026-06-09 — Ingested via /read-paper (effort med). Source: arXiv abs (title/authors/venue) + ar5iv HTML for section anchors (arxiv.org/html 404'd, so `html:` omitted). Code: none found — project page nadunranawaka1.github.io/sail-policy says "Code (Coming Soon)". Note: human is likely a co-author — take-prompts are deliberately pointed.

**AI reading notes (mine — not 'Your take'):**
- **Pros:** Names a genuinely new problem (faster-than-demo execution) and formalizes *why* it's hard ([S3](https://ar5iv.labs.arxiv.org/abs/2506.11948#S3)) instead of just demoing a speedup; the commanded-vs-reached pose distinction is a clean, transferable insight. Deployment-time, no retraining. Two platforms + 12 tasks is real coverage, and the ablation honestly isolates which component carries the load.
- **Cons:** Four tightly-coupled components make it hard to know which generalizes vs. which is hand-tuned per platform; "motion complexity" for speed modulation looks heuristic and task-shaped. The 4× (sim) vs 3.2× (real) gap is the interesting tension — what closes it is left implicit, and the ceiling itself isn't characterized analytically. Eval skews quasi-static manipulation; no truly dynamic/forceful contact where re-timing should bite hardest.
- **How to improve (esp. world-action-model setting):** Tie the speed ceiling to a model-predicted dynamics-feasibility bound rather than a complexity heuristic; with a world-action model you could *predict* where speed-up induces OOD states and modulate proactively instead of reactively. Learn the controller-invariant target jointly with the dynamics model so "reached pose" is forecast, not just tracked.
- **Unique challenge in the WAM setting:** A world-action model's rollout is time-parameterized at demo speed — re-timing execution silently changes the dynamics the model is conditioned on, so its imagined future and the realized future diverge. SAIL re-times the *command*; a WAM would also need to re-time (or re-condition) its *prediction horizon*, otherwise the model's own rollout becomes the new source of distribution shift.
