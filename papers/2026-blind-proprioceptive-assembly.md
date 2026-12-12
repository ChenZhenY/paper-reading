---
title: "Blind Precise Assembly: Proprioceptive Sim-to-Real Peg-in-Hole for Diverse Parts"
short: Blind Assembly
authors: [Antonia Bronars, Younghyo Park, Kushal Kedia, Pulkit Agrawal]
year: 2026
venue: preprint
summary: "Joint-history PPO policies search-and-assemble without vision, force, or tactile; they beat wrist-camera policies on unseen parts; mjfit keeps clearances exact."
url: https://younghyopark.me/blind-proprioceptive-assembly/
pdf: https://arxiv.org/pdf/2610.23849
html: https://arxiv.org/html/2610.23849
code: https://github.com/younghyopark/mjfit
topics: [proprioception, reinforcement-learning, contact-rich-manipulation, robotic-manipulation]
status: skimmed
rating:
related:
  - 2026-impact-internal-model-predictive-control-forceful
  - 2026-forceharness-turning-force-into-action
  - 2026-contact-grounded-policy-visuotactile
  - 2026-touchwam-tactile-dexterous-world-action
  - 2022-learning-preconditions-hybrid-force-velocity-controllers
  - 2025-sonic-supersizing-motion-tracking-humanoid
added: 2026-12-12
---

# Blind Precise Assembly: Proprioceptive Sim-to-Real Peg-in-Hole for Diverse Parts

## Key insights
Contribution: is the proprioceptive channel that legs use for locomotion enough for millimeter-scale assembly through *light* contact? Yes — 0.6 s of joint positions/velocities, FK pose/twist, and previous actions, with no image, F/T, tactile, hole pose, or part model. The latent encodes lifted/searching/inside and swapping it changes actions 1.3–3×, so the search is reactive, not a spiral. Contact at a rim transfers across shapes; appearance does not — the blind policy beats a matched wrist-camera policy on unseen geometry. A training-only decoder reconstructs 64-point free/touching/inside labels from that latent and is dropped at deploy.

## Implementation & results
mjfit: plate → convex prisms; peg = outline offset by clearance; curves circumscribed (error = extra play). Threads/gears. CoACD/V-HACD/SDF fill or jam at 20 µm; mjfit ≤2.6 µm, ~10× faster than SDF. PPO, 12,288 mjlab worlds, sparse+milestones, asymmetric critic. TCN over H=30 (0.6 s, unablated) → 32-d z → MLP joint increments; impedance on a Flexiv model with identified armature/damping/friction; no obs noise. Frozen 50 Hz on Rizon 4S: 173/237 (73%) on 8 pegs (0.5–1.5 mm); gear/nut 98%/93%. Contact CE: 2.7–5.1× fewer steps to 90%. Probe: 70% 7-mode acc from z vs 56% current obs; real inside-recall 62% vs 100% sim. Last-mile: starts already touching.

## How this relates to what I've read
**Contribution type: new idea + implementation** — joints as the *only* contact channel for last-mile assembly, plus a generator that makes training at true clearance possible.

- **Same joints, different consumer vs [[2026-impact-internal-model-predictive-control-forceful]] and [[2026-forceharness-turning-force-into-action]].** IMPACT regresses a wrench from torque residuals and feedforwards torque. ForceHarness tares joint-torque and returns (value, σ) to a frozen model. This paper never estimates a wrench: the policy *is* the search, reading a 0.6 s joint/action history. Contact is inferred from motion mismatch, not from a force number.
- **Contradicts the tactile-necessary stance of [[2026-contact-grounded-policy-visuotactile]] and [[2026-touchwam-tactile-dexterous-world-action]] for this task class.** CGP needs a tactile sensor + compliance map; TouchWAM a 67-region touch stream. Blind Assembly claims last-mile peg/gear/nut search generalizes *better* without vision or touch, because a rim contact transfers and appearance does not. Caveat: every episode starts already in contact.
- **[[2022-learning-preconditions-hybrid-force-velocity-controllers]] also uses proprioception for contact-rich work**, but the skill is an analytic hybrid controller gated by a learned precondition. Here the search itself is the learned policy; no hole pose is given.
- **Opening contrast with [[2025-sonic-supersizing-motion-tracking-humanoid]] / legged proprioception:** those contacts are large and forceful. This paper asks whether the same channel works when the contact is light and the opening is a millimeter.

Deep links: the question [§1](https://arxiv.org/html/2610.23849#S1); mjfit [§2.2](https://arxiv.org/html/2610.23849#S2.SS2); contact decoder [§2.3](https://arxiv.org/html/2610.23849#S2.SS3); mode probe [§3.2](https://arxiv.org/html/2610.23849#S3.SS2); OOD vs vision [§3.3](https://arxiv.org/html/2610.23849#S3.SS3); real 73% [§3.4](https://arxiv.org/html/2610.23849#S3.SS4); last-mile limits [§5](https://arxiv.org/html/2610.23849#S5).

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->

**Initial take (Zhenyang — from prompt, 2026-12-12)** 🟢 — *your words, recorded; edit/expand freely.*
- Formulation: proprio-only (blind) to identify the search strategy, and generalize in low-visibility scenes and more different holes and parts. Can robots exploit the same signal for precise, contact-rich assembly? And they show it is more general.
- Training signal: they add a reconstruction of the shape of the contact signal.
- The mjfit library: convex decomposition for assembly parts and tasks. Important to use.

**Open prompts** (🟡 — mine to provoke, yours to answer; mark 🟢 when done):
- [ ] **Critical — what did they actually reconstruct?** The aux head is class-weighted CE on 64 sampled points (free / touching / inside), dropped at deploy — not a force/torque waveform. A linear probe reads 7 discrete modes from z at 70% (chance 14%), confuses near vs far search, and on the robot inside-recall is 62% vs 100% in sim. Is that enough "shape of the contact signal" for the assemblies you care about, or do you still need measured wrench/tactile?
- [ ] **Critical — the sim-to-real bet is unablated.** History is fixed at H=30 (0.6 s). No observation noise is added. Transfer leans on system-ID of armature, damping, and friction, plus starts already touching the plate a few centimeters from the hole. Which of those would you break first: shorter history, encoder noise, a worse ID, or a 10 cm approach?
- [ ] **Creative — what would you do next from the formulation?** You liked blind search for low-visibility + diverse holes. Is the next experiment a visual/agent layer that only has to get the part *onto* the fixture ([[2026-forceharness-turning-force-into-action]] as the approach primitive, this policy as last-mile), or a contact decoder you *keep* at deploy and return as a ForceHarness-style tool result?
- [ ] **Goal-driven — mjfit, then what?** You flagged it as important to use. What's the first asset you'd generate that CoACD would fill (connector with islands? custom thread?), and what clearance do you actually need? Policy training code is not in the mjfit repo — is the generator enough, or do you need the PPO stack too?
- [ ] **Goal-driven — sys0 vs search skill.** Your IMPACT note wanted traj in, force out, at high rate. This policy *is* the search, reading joints not commanding force. Does proprio-history-as-contact belong in sys0 (the sensor), sys1 (the last-mile skill), or as the cheap substitute for tactile in CGP's triplet?

## Q&A log
- **2026-12-12 — ingested via `/read-paper` (effort: med).** Sources: project page `https://younghyopark.me/blind-proprioceptive-assembly/` + arXiv HTML `https://arxiv.org/html/2610.23849` (id 2610.23849). Code `https://github.com/younghyopark/mjfit` (generator only; policy training code not found on the project page). Human flagged four things: (1) blind proprio formulation + OOD generality, (2) contact-signal reconstruction as training signal, (3) mjfit as a library to use, (4) caveats on reconstruction precision, history length, sensor accuracy/system ID, and key resources. Deep-link anchors follow arXiv HTML section ids and were not click-verified. Word-limit check passed; information-gain verifier passed all three extracted sections. Pass 2 only; pass 3 (`/go-deeper`) outstanding.
