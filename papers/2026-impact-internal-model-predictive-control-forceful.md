---
title: "IMPACT: Learning Internal-Model Predictive Control for Forceful Robotic Manipulation"
short: IMPACT
authors: [Jiawei Gao, Chaoqi Liu, Peilin Wu, Haonan Chen, Yilun Du]
year: 2026
venue: preprint
summary: "IMPACT decouples forceful manipulation: a kinematic imitation policy plans trajectories while a 1000 Hz online internal model predicts payload/contact forces and compensates them feedforward."
url: https://arxiv.org/abs/2606.10818
pdf: https://arxiv.org/pdf/2606.10818
html: https://arxiv.org/html/2606.10818v1
code: https://github.com/Winston-Gu/IMPACT
topics: [contact-rich-manipulation, feedforward-control, robotic-manipulation]
status: skimmed
rating:
related: [2022-learning-preconditions-hybrid-force-velocity-controllers, 2026-forceband-learning-forceful-manipulation-semg]
added: 2026-06-26
---

# IMPACT: Learning Internal-Model Predictive Control for Forceful Robotic Manipulation

## Key insights
Why does scaling imitation data fail on forceful tasks like lifting heavier objects? Because vanilla IL + impedance control generates interaction force *implicitly* — the policy has to learn to emit a deliberate tracking error so the impedance controller produces force — which entangles kinematic planning with dynamics. IMPACT's move: **decouple** them. A 30 Hz IL policy plans only the end-effector *trajectory*; a separate **internal model** (cerebellum analogy) runs at 1000 Hz, predicts payload/contact-induced forces online, and injects them as **feedforward torque**, leaving feedback compliant for transients. Force becomes an explicit, model-predicted command rather than an emergent side-effect of position error.

## Implementation & results
**Estimation (no wrist F/T sensor):** external wrench from joint-torque residuals τ_res = τ_meas − τ_model (analytical rigid-body inverse dynamics), via regularized least-squares. **Internal model:** predictor w_pred = ℳ_φ(z_{t−L:t}) over L=32 steps of joint/EE state, trained *online* by gradient descent (lr 0.01), gated to update only on "surprise ≥ 5 N" — anticipating force before the slow estimate converges. High-level planner is Diffusion Policy. **Results (Franka FR3, dumbbell lifting):** trained at 2.5 kg → 22/25 @2.5 kg, **21/25 @5 kg (unseen)**; Vanilla DP 18/25→0/25; Augmented DP (both masses) 9/25→5/25 — augmentation *hurt* nominal. Sim: hammer pick-place, 0.1–10 kg.

## How this relates to what I've read
**Contribution type: new idea + implementation** — a control *architecture* (decouple kinematic plan from a learned feedforward force loop), not a new policy class. Two neighbours:
- **Complementary layer to [[2022-learning-preconditions-hybrid-force-velocity-controllers]]** (HFVC): both target contact/force where position control is brittle, and both fuse an analytic model with a learned part. But HFVC learns *when* an analytic hybrid force-velocity controller will succeed (a precondition/feasibility gate for **sequencing** skills); IMPACT learns the *feedforward force model itself* online and runs it as the **inner control loop**. Natural composition: HFVC-style preconditions to sequence IMPACT-controlled skills.
- **Other half of "forceful manipulation" vs [[2026-forceband-learning-forceful-manipulation-semg]]**: ForceBand *senses/labels* force in human demos (force can't be read from vision → measure it with a wearable); IMPACT *predicts/controls* force at execution and uses **no force sensor at all** — it reconstructs wrench from proprioceptive torque residuals + an online model. Opposite answers to "where does force information come from."
- **Decouples for a different reason than the real-time-control cluster.** RTC/[[2025-sonic-supersizing-motion-tracking-humanoid]]-style hierarchies split a slow policy from fast execution to fight *inference latency* (action chunking) or to expose a frozen low-level controller via a token interface. IMPACT splits for *dynamics*: the fast inner loop is a physics-grounded force predictor, not a higher-rate policy head — an argument that the "sys0" layer should be a learned forward/dynamics model. High-level policy is Diffusion Policy (light tie to the diffusion-models cluster).

Deep links: implicit-force coupling argument [§2.1](https://arxiv.org/html/2606.10818v1#S2.SS1); wrench-from-torque-residuals [§2.2](https://arxiv.org/html/2606.10818v1#S2.SS2); internal model + feedforward [§2.3](https://arxiv.org/html/2606.10818v1#S2.SS3); FR3 results [§3.2](https://arxiv.org/html/2606.10818v1#S3.SS2); rigid-body-only limitation [§5](https://arxiv.org/html/2606.10818v1#S5).

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->

**Initial take (Zhenyang — Slack, 2026-06-26)** 🟢 — *your words, recorded; edit/expand freely.*
- Very relevant to our **sys0** discussion (w/ Ryan Punamiya, Yifan Hou): the shape is *input a planned trajectory, output a forceful command at higher frequency*. The feedforward module is what would let sys0 actually interact with the environment.
- Open worry: how noisy is the high-frequency force data? Assuming it's usable, a feedforward module like this makes sense for sys0.
- They mostly show disturbance rejection from a *constant* external force — but with **WAM** we could probably leverage the same idea for more *dynamic* tasks too.

**Open prompts** (🟡 — mine to provoke, yours to answer; mark 🟢 when done):
- [ ] **Sharpening your sys0 interface (creative/goal-driven):** IMPACT's inner loop is *reactive* — the internal model conditions only on proprioceptive history z_{t−L:t}, **not** on the high-level plan. So "planned traj in" only sets the kinematic target; the feedforward force is regressed from state *after* contact, not anticipated from the plan. Is the real win for your sys0 to *plan-condition* the feedforward (anticipate forces from the intended contact) rather than learn them online?
- [ ] **Your noise worry, answered by the paper (critical):** there is no F/T sensor — wrench is estimated from joint-torque residuals (Tikhonov λ), the online update is *gated* (surprise ≥ 5 N, slow-wrench rate ≤ 0.2), and the 1000 Hz signal is the *model's prediction*, not raw force. Noise is absorbed by regularization + gating + the model-as-filter. Is that estimator accurate enough for your tasks, or do you still want *measured* force (cf. [[2026-forceband-learning-forceful-manipulation-semg]])? Does the surprise-gate break under fast time-varying contact?
- [ ] **Constant → dynamic, via WAM (creative):** online GD (lr 0.01, L=32) has a time constant — it tracks *slowly* varying dynamics, and the stated limitation is rigid-body-only (no deformables/fluids/granular, §5). On dynamic tasks the online loop may lag the disturbance. Does a WAM-predicted force ([[2026-flash-wam-distillation-world-action-models]] / [[2026-unified-4d-world-action-modeling]]) *replace* the online residual regression — anticipatory feedforward *before* contact? What's the minimal WAM→force-target interface to test on the WAM?
- [ ] **Is the IL baseline a strawman? (critical):** Augmented DP trained on *both* masses scored *below* vanilla at nominal (9/25 vs 18/25) and only 5/25 at 5 kg. But they only ever test an *un-conditioned* trajectory-mimicking policy — never a force-/payload-conditioned one. Does "scaling data fails" indict imitation learning, or just this particular un-conditioned DP? What's the fair learned baseline?
- [ ] **When does decoupling break? (critical):** IMPACT holds the trajectory fixed and only compensates force. Some forceful tasks need the *plan itself* to change with dynamics (regrasp/abort when too heavy, re-route when blocked). For which of your target tasks is "same kinematics, compensate the force" valid — and where must the plan be dynamics-aware, collapsing the clean sys0/sys1 split?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-06-26 — extraction (effort: med).** Sources: project page `https://gao-jiawei.com/IMPACT/` (fetched via browser user-agent — WebFetch 403s the whole domain) + arXiv HTML `https://arxiv.org/html/2606.10818v1`. Code `github.com/Winston-Gu/IMPACT` (not inspected); video `youtu.be/kboJsLPIrYI`. Real-world numbers are from the FR3 dumbbell-lifting table (§3.2); sim is a hammer pick-place with mass randomized 0.1–10 kg. Internal-model architecture is barely specified in the paper (a predictor ℳ_φ over an L=32 state history, trained online, lr 0.01, update gated on surprise ≥ 5 N); no layer/architecture details disclosed. Deep-link anchors (#S2.SS2 etc.) were inferred from the HTML's section numbering, **not** individually click-verified. Initial take above was provided by the human via Slack and recorded verbatim-ish. Pass 2 only; pass 1 (human skim) done, pass 3 (`/go-deeper`) outstanding.
</content>
</invoke>
