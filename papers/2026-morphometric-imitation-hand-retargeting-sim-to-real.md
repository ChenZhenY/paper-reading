---
title: "Morphometric Imitation: From Morphology and Contact Aware Hand Retargeting to Sim-to-Real Visuomotor Policy"
short: "Morphometric Imitation"
authors: [Tara Sadjadpour, Siming He, C. K. Wolfe, Haozhi Qi, Lea Wilken, S. Shankar Sastry, Claire Tomlin, Jitendra Malik]
year: 2026
venue: preprint
summary: "Contact-preserving kinematic hand retargeting (MMO) → residual RL for dynamic feasibility → distilled visuomotor policy; one human demo, three hands, 89.3% zero-shot real success."
url: https://arxiv.org/abs/2609.28660
pdf: https://arxiv.org/pdf/2609.28660
html: https://arxiv.org/html/2609.28660
code: https://github.com/tsadja/morphometric
topics: [retargeting, human-video, reinforcement-learning, robotic-manipulation]
status: queued
rating:
related: [2026-do-as-i-do-dexterous-manipulation-data, 2026-forceband-learning-forceful-manipulation-semg, 2026-zero-wam-in-context-world-action-modeling]
added: 2026-09-27
---

# Morphometric Imitation: From Morphology and Contact Aware Hand Retargeting to Sim-to-Real Visuomotor Policy

> **Queued — not yet read.** Frontmatter + links only. Run `/read-paper papers/2026-morphometric-imitation-hand-retargeting-sim-to-real.md` to ingest.

## Hot take (AI, pre-read)
Reads as the retargeting half of [[2026-do-as-i-do-dexterous-manipulation-data]] (same Malik lineage) made morphology-explicit: instead of throwing a noisy reference at MPPI and hoping dynamics fix it, it first solves a *contact-preserving* kinematic map across hand shapes, then lets residual RL clean up feasibility — the headline "contact F1 +8 across every hand" is the claim that the kinematic stage, not the RL, is where the gain lives. Still infers contact geometry from vision, so it sits on the Do-as-I-Do side of the disagreement with [[2026-forceband-learning-forceful-manipulation-semg]] about whether force must be *measured*. The test to run when reading: does "one human demo → 30 objects" hold because of the retargeting, or because residual RL + distillation is doing the generalization and the demo is little more than a grasp prior?

## Why queued
- [ ]

## Q&A log
- **2026-09-27 — added via `/add-to-list` (unread).** Fetched project page `morphometricimitation.github.io` only (abstract + links); arXiv 2609.28660, code `github.com/tsadja/morphometric`. Topics reused: `retargeting`, `human-video`, `reinforcement-learning`, `robotic-manipulation`; nothing minted. `related:` = Do-as-I-Do (nearest neighbour), ForceBand (contact-inference vs measurement axis), Zero-WAM (human-video-as-source without retargeting).
