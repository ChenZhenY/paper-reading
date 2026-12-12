---
title: "RoboTac: Scalable Vision-Based Tactile Sensor Simulation for Contact-Rich Manipulation"
short: RoboTac
authors: [Dongyu Luo, Kelin Yu, Ruohan Gao]
year: 2026
venue: "CoRL 2026"
summary: "Decouples elastomer contact dynamics from appearance, then offers a fast optical renderer or a reference-guided neural renderer for vision-based tactile sensors."
url: https://dongyuluo.github.io/robotac/
pdf:
html:
code:
topics: [tactile-simulation]
status: queued
rating:
related:
  - 2025-taccel-gpu-tactile-simulation
  - 2026-contact-grounded-policy-visuotactile
added: 2026-12-12
---

# RoboTac: Scalable Vision-Based Tactile Sensor Simulation for Contact-Rich Manipulation

> **Queued — not yet read.** Frontmatter + links only. Run `/read-paper papers/2026-robotac-scalable-tactile-sensor-simulation.md` to ingest.

## Hot take (AI, pre-read)
Same hole as [[2025-taccel-gpu-tactile-simulation]] next to [[2026-contact-grounded-policy-visuotactile]]: CGP consumes a visuotactile trajectory and never says where the gel image comes from. From the landing page, RoboTac splits that problem into one contact state and two renderers — optical for throughput, neural and reference-guided for a real sensor's look. The test when reading is whether the neural renderer is what transfers to a real GelSight or DIGIT policy, or whether the shared contact state was enough and the renderer is cosmetics.

## Why queued
- RoboTac is better than Taccel, and more realistic. *(Zhenyang, 2026-12-12)*

## Q&A log
- **2026-12-12 — added via `/add-to-list` (unread).** Fetched the project page only. No arXiv, PDF, or code link on that page. Title, authors, and the one-paragraph description are from the author's homepage listing, which also marks CoRL 2026 and an ICCV CDEL Workshop oral (2025). Minted `tactile-simulation`. `related:` = Taccel (the comparison named in Why queued) and CGP (the only visuotactile policy in the DB).
