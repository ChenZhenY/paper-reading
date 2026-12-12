---
title: "Cléo: From Robot-Use To Robot-Dev Agents"
short: Cléo
authors: [Junyi Zhang, Wenli Xiao, Zihan Wang, Jiaxin Ge, Chuyao Fu, Haozhe Jiang, Ken Zheng, Shaofeng Yin, Xiuyu Li, Pieter Abbeel, Guanya Shi, Trevor Darrell, Angjoo Kanazawa, Haiwen Feng]
year: 2026
venue: blog
summary: "A robot-dev agent rebuilds the scene in sim, generates privileged demonstrations, distills a ~45 ms student, and leaves the real-time loop."
url: https://cleo.blog/
pdf:
html:
code:
topics: [robot-dev-agents, agentic-robotics, real-time-control, robotic-manipulation]
status: skimmed
rating:
related:
  - 2026-training-reasoning-models-simulation-real-robots
  - 2026-envisioning-agentic-robotics
  - 2026-pi-0-7-steerable-generalist-robot-model
  - 2025-real-time-chunking-action-flow-policies
  - 2026-forceharness-turning-force-into-action
  - 2025-sonic-supersizing-motion-tracking-humanoid
added: 2026-12-02
---

# Cléo: From Robot-Use To Robot-Dev Agents

## Key insights
Contribution: where should a frontier model sit if the robot must stay reactive? Cléo's answer is outside the control loop: from one real observation it rebuilds the scene (agentic real2sim), writes controllers or runs RL with privileged state, and post-trains a student that sees only cameras and joint state. Privileged state is the lever — Astra's sim pickup goes 65.7%→100% — and two loops amortize search: the teacher DAgger-corrects student failures in sim, and real rollouts widen the sim (cups landing outside the modeled range). Once frozen, the agent is gone.

## Implementation & results
Student is post-trained π0.5, ~45 ms/inference on an RTX 5090; a Qwen3.6-35B NAT alternative is ~83 ms/chunk and hits 64.3% sim pickup by V3, matching Astra-direct 65.7%. Async Qwen3.8-27B picks the next skill at ~140 ms. Successful sim pickups cost the VLA ~0.3 s of inference vs Astra's 74 s. Real pickup rises 18.3%→88.3% over six versions (60 trials); sim 14.3%→94.3% (70 trials, different objects). Qualitative 1× demos: air hockey, ping-pong juggling, pin insertion, flashlight, marker writing/toss, six-arm cup stacking. Shoelace and box-fold still need a reference video plus human guidance, even in sim; rope and paper do not transfer.

## How this relates to what I've read
**Contribution type: new deployment split**, implemented as one pipeline. It inverts the robot-use pole already in the DB: the frontier model is the developer, not the policy.

- **[[2026-training-reasoning-models-simulation-real-robots]] keeps the LM in the loop** (~4.3 s/round, JSON poses, sim-only RL). Cléo uses that same class of model only in simulation, where privileged state lifts pickup from 65.7% to 100%, then post-trains a student. The 74 s vs 0.3 s inference comparison is the argument. This is amortization, not a new VLA: the student is π0.5, whose steerable descendant in the DB is [[2026-pi-0-7-steerable-generalist-robot-model]], which this blog does not use.
- **Same deadline, different place to hide the slow model.** [[2025-real-time-chunking-action-flow-policies]] inpaints through VLA latency. [[2025-sonic-supersizing-motion-tracking-humanoid]] freezes a fast tracker under a slow token interface. [[2026-envisioning-agentic-robotics]] says the world should not pause while S2 thinks. Cléo deletes S2 from deployment; the only async piece left is a ~140 ms skill chooser.
- **Force is imitated, not returned.** Writing, uncapping, and tossing are the "forceful" claims. Nothing like [[2026-forceharness-turning-force-into-action]]'s (value, σ) comes back, and the admitted failures — rope, paper, shoelace and box-fold without a reference video — are the contact regime that harness is built to measure.
- **ENPIRE** (Xiao et al., CoRL 2026, cited, not in the DB) runs a similar correction loop on the real robot. Cléo's extra move is editing the simulator from real misses instead of correcting on hardware.

Deep links (blog anchors, not click-verified): the split [From Robot-Use To Robot-Dev](https://cleo.blog/#from-robot-use-to-robot-dev), the pipeline [Cléo](https://cleo.blog/#cléo-a-robot-dev-agent), pickup numbers [Results](https://cleo.blog/#results-on-the-real-robot), admitted failures [Limitations](https://cleo.blog/#limitations).

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Critical — which claims are measured?** Pickup has a curve (real 18.3%→88.3%, 60 trials; sim on different objects). Air hockey, pin insertion, writing, tossing, and six-arm stacking are 1× videos. What number would you require before "reactive, precise, and forceful" is a result rather than a demo reel?
- [ ] **Critical — which human cost actually moved?** "Zero task-specific human demos" still spends a frontier coding agent, task-specific teacher code, and, for shoelace and box-fold, a reference video plus human guidance. Is the avoided cost teleop, reward design, or task specification?
- [ ] **Creative — fix the sim, or fix the policy?** ENPIRE corrects on hardware. Cléo's real loop widens the simulator (the cup range). When is editing the sim the right gradient, and when does it hide the gap the rope and paper clips already show?
- [ ] **Goal-driven — force under the student, or inside it?** For insert / write / toss, is a 45 ms π0.5 that never reports force enough, or do you still want a [[2026-forceharness-turning-force-into-action]]-style primitive under it so contact stays explicit?
- [ ] **Against [[2026-training-reasoning-models-simulation-real-robots]].** PEAR's bet was that the reasoning model should stay the policy. Cléo says that costs ~74 s and should be amortized, then uses Astra anyway — in sim, with privileged state — as the data generator. Does that kill robot-use at deploy time only, or as a research bet entirely?

## Q&A log
- **2026-12-02 — ingested via `/read-paper` (effort: med).** Source: blog `https://cleo.blog/` (fetched 2026-12-02). No arXiv, PDF, or code repo on the page; `pdf` / `html` / `code` left blank. Venue set to `blog`. Authors and the bibtex block are from the page (UCB, CMU, Magenta Labs / Impossible Inc.). Blog heading anchors were guessed from the visible headings and not click-verified. Human flagged this, with ForceHarness, as the current focus. Pass 2 only; pass 3 (`/go-deeper`) outstanding. Quantitative claims are as printed on the page; non-pickup skills have no success table there.
