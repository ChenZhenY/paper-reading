---
title: "TACTX: Learning Shared Tactile Representations Across Diverse Sensors"
short: TACTX
authors: [Junsung Park, Sachin Bhadang, Carmelo Sferrazza, Sha Yi, Xiaolong Wang]
year: 2026
venue: "CoRL 2026"
summary: "A shared latent, trained on paired contacts, aligns resistive, magnetic, and vision-based touch so a policy transfers zero-shot across sensors."
url: https://arxiv.org/abs/2606.31236
pdf: https://arxiv.org/pdf/2606.31236
html: https://arxiv.org/html/2606.31236
code: https://github.com/tactx-project/TactX
topics: [tactile-sensing]
status: queued
rating:
related:
  - 2026-contact-grounded-policy-visuotactile
  - 2026-robotac-scalable-tactile-sensor-simulation
added: 2026-12-12
---

# TACTX: Learning Shared Tactile Representations Across Diverse Sensors

> **Queued — not yet read.** Frontmatter + links only. Run `/read-paper papers/2026-tactx-shared-tactile-representations.md` to ingest.

## Hot take (AI, pre-read)
[[2026-contact-grounded-policy-visuotactile]] already compresses touch to a latent, then the contact map stays one sensor and one controller. TACTX looks like the alignment that note never did: opposing-finger pairs, contrastive loss plus cross-reconstruction, one 16-d space over resistive, magnetic, and vision-based sensors. The test beside [[2026-robotac-scalable-tactile-sensor-simulation]] is whether those simultaneous real touches are what lets a policy swap sensors, or whether 27.5%→45.9% is the decoder having already seen the target sensor.

## Why queued
- tactile alignment dataset collection for contrastively learn the underlying latent across sensors *(Zhenyang, 2026-12-12)*

## Q&A log
- **2026-12-12 — added via `/add-to-list` (unread).** Project page plus the arXiv id on it (`2606.31236`); abstract not opened. Venue from the page BibTeX (CoRL 2026). Code `tactx-project/TactX`; paired-contact dataset `huggingface.co/datasets/TactX/TactX` (no dataset field in the schema). Filed under `tactile-sensing`, not `tactile-simulation`: this aligns real sensors, it does not render them. `related:` = CGP (sensor-specific tactile latent) and RoboTac (one contact state, many vision-based sensors, in sim).
