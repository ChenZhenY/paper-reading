---
title: "Realtime-VLA V2: Learning to Run VLAs Fast, Smooth, and Accurate"
short: "Realtime-VLA V2"
authors: [Chen Yang, Yucheng Hu, Yunchao Ma, Yunhuan Yang, Jing Tan, Haoqiang Fan]
year: 2026
venue: preprint
summary: "Full-stack recipe to run a trained VLA fast, smooth, accurate: measure, compensate end-to-end latency; cast speed-up as human-in-the-loop regression; frame the ceiling as a roofline."
url: https://arxiv.org/abs/2603.26360
pdf: https://arxiv.org/pdf/2603.26360
html: https://arxiv.org/html/2603.26360
topics: [real-time-control, robotic-manipulation]
status: skimmed
rating:
related: [2025-real-time-chunking-action-flow-policies, 2025-sail-faster-than-demonstration-imitation]
added: 2026-06-09
---

# Realtime-VLA V2: Learning to Run VLAs Fast, Smooth, and Accurate

## Key insights
Contribution: a full-stack recipe for *executing* a trained VLA on a real arm fast, smooth, and accurate — not a new policy. This is a **systems/deployment report, not a single-algorithm paper**. The non-obvious moves: (1) measure end-to-end temporal delays (camera, proprioception, motion) by hand to ~5 ms and *compensate* rather than ignore them; pre-sending commands "ahead of time" [doesn't help](https://arxiv.org/html/2603.26360#S3) because lag is control-loop, not transport. (2) Cast speed-up as a **human-in-the-loop regression** — operators throttle during rollouts — instead of an overfit-prone failure-rate predictor. (3) Frame the speed ceiling as a [roofline](https://arxiv.org/html/2603.26360#S7): motion-bounded vs control-bounded.

## Implementation & results
Stack on a DOS W1 / Airbot Play arm + RealSense D435 ([§3.2](https://arxiv.org/html/2603.26360#S3)): **calibration** (sinusoidal motion at 120 fps; delays t_camera≈55 ms, t_proprio≈50 ms, t_motion≈150 ms), **post-processing** (temporal smoothing via QP bounding accel/jerk; spatial MPC via acados, first-order arm model `q_{k+1}=a·q_k+(1−a)·y_k`), and **learned speed** (regress a throttle target ~1× human). Tasks: shirt-folding, PCB placement (0.2 mm), pick-and-latch. Results are **almost entirely qualitative** — velocity/jerk profiles (Fig 8) and failure-vs-speed clustering at 1×/2×/3×; **no success rates, cycle times, throughput, trial counts, or baselines reported** ([§6](https://arxiv.org/html/2603.26360#S6)).

## How this relates to what I've read
Same *goal* — beat demonstration/real-time speed — as [[2025-real-time-chunking-action-flow-policies]] (algorithmic latency-hiding inside chunked flow policies) and [[2025-sail-faster-than-demonstration-imitation]] (faster-than-demo imitation), but this attacks it from the **systems/deployment** end: calibration, MPC, hardware ceiling — orthogonal, complementary layers, not a competing algorithm. The rest of the DB is non-adjacent: TAMP + learned manipulation ([[2022-search-based-task-planning-learned-skill-effect]], [[2020-deep-affordance-foresight-planning-through]]), LLM scaling ([[2022-training-compute-optimal-chinchilla]]), and generative vision ([[2026-chordedit-one-step-low-energy-transport]]).

## 🟡 Your take (open)
- [ ] Critical: this is one lightweight arm + three tasks with *no* success-rate/cycle-time numbers or baselines. How much is transferable method vs. hardware/task-specific tuning of this exact rig? Is anything here genuinely novel, or careful engineering of known parts (QP smoothing, MPC, sysID)? Could you reproduce the speed-ups without their proprietary stack/operators?
- [ ] Creative: which component is the *real* speed bottleneck — calibration accuracy, the MPC tracker, or the learned throttle — and what would you do next to push past "near-human"?
- [ ] World-action-model prompt: design a systems stack for a *reactive* VLA — now make the policy a heavy world-action model that must also roll out futures in the loop. What breaks or is newly needed (latency budget, async rollout vs. control, when-to-replan, horizon vs. smoothing)?
- [ ] Goal-driven: as a manipulation researcher, is "execution speed at fixed policy" a capability you care about, or a distraction from policy quality/generalization?

## Q&A log
2026-06-09 — Ingested via /read-paper (effort med). Source: arXiv HTML (https://arxiv.org/html/2603.26360, renders fully) + abs page confirmation. Code: none found — only a project page with un-accelerated videos/inference traces (https://dexmal.github.io/realtime-vla-v2/).

**AI reading notes (mine — not 'Your take'):**
- **Pros:** Honest, useful full-stack engineering; the parts (hand-measured delays to ~5 ms, QP+MPC post-processing, human throttle regression) are individually sensible and the "compensate delay, don't pre-send" and roofline framings are clarifying. Code-page traces aid partial reproducibility; targeting ~1× rather than max speed is disciplined.
- **Cons:** Weak as evidence — **no success rates, cycle times, throughput, trial counts, or baselines**; "near-human / approaching hardware limit" is asserted from video + jerk plots, and the §7 roofline gives no actual joint speed/accel limits to anchor "motion-bound." n=1 arm, 3 tasks; human-in-the-loop throttle quietly imports operator skill into the result.
- **How to improve (esp. world-action-model setting):** Report quantified success×speed curves with seeds/trials and an ablation per component; publish the arm's kinematic limits to ground the roofline; add a no-vision-system baseline. For WAMs: budget *rollout* compute alongside control latency and make replanning asynchronous so prediction never stalls the loop.
- **Unique challenge in the WAM setting:** A reactive VLA emits actions cheaply; a world-action model must also imagine futures *inside* the control period, so the latency/jerk story couples to rollout horizon and compute — the throttle now trades speed against prediction depth, and stale rollouts (not just stale frames) become a new error source the calibration/MPC layer here doesn't model.
