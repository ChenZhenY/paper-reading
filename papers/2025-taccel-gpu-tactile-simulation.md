---
title: "Taccel: Scaling Up Vision-based Tactile Robotics via High-performance GPU Simulation"
short: Taccel
authors: [Yuyang Li, Wenxin Du, Chang Yu, Puhao Li, Zihang Zhao, Tengyu Liu, Chenfanfu Jiang, Yixin Zhu, Siyuan Huang]
year: 2025
venue: preprint
summary: "A GPU simulator coupling IPC and ABD for robots, vision-based tactile sensors, and objects, at 18× real time across thousands of parallel environments."
url: https://arxiv.org/abs/2504.12908
pdf: https://arxiv.org/pdf/2504.12908
html: https://arxiv.org/html/2504.12908
code:
topics: [tactile-simulation]
status: queued
rating:
related:
  - 2026-robotac-scalable-tactile-sensor-simulation
  - 2026-contact-grounded-policy-visuotactile
added: 2026-12-12
---

# Taccel: Scaling Up Vision-based Tactile Robotics via High-performance GPU Simulation

> **Queued — not yet read.** Frontmatter + links only. Run `/read-paper papers/2025-taccel-gpu-tactile-simulation.md` to ingest.

## Hot take (AI, pre-read)
Reads as a parallel contact solver for the images [[2026-contact-grounded-policy-visuotactile]] treats as given: IPC plus affine body dynamics, sold on throughput (18× real time, thousands of environments on one GPU), with sim-to-real claimed on recognition, grasping, and articulated objects. The open question beside [[2026-robotac-scalable-tactile-sensor-simulation]] is whether that speed is a gel renderer or a rigid-body contact engine with a tactile camera bolted on. The abstract's "realistic tactile signals" is the claim to check, not the FPS.

## Why queued
- Queued next to RoboTac. Zhenyang (2026-12-12): RoboTac is better than Taccel, and more realistic.

## Q&A log
- **2026-12-12 — added via `/add-to-list` (unread).** Abstract from arXiv abs `2504.12908`. The link given was the docs site `https://taccel-simulator.github.io/`, which names a code repo but not its URL, so `code:` is blank. Minted `tactile-simulation`. `related:` = RoboTac and CGP.
