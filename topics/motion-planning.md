---
area: robotics
---

# motion-planning

Generating a single collision-free, near-optimal **continuous trajectory** from start to goal —
the geometric/continuous half of planning, distinct from task-level skill sequencing (see
[task-and-motion-planning](task-and-motion-planning.md)). The thread here is *neural / generative*
motion planning: learn the trajectory distribution directly instead of running a sampling- or
optimization-based planner online.

- [Cascaded Diffusion Models for Neural Motion Planning (2025)](../papers/2025-cascaded-diffusion-neural-motion-planning.md)
  — **CDM-Plan**: a coarse-to-fine cascade of trajectory-diffusion models; each level denoises a
  denser plan conditioned on the (noised, interpolated) level above. Replaces search entirely with a
  generative sampler; relates to [diffusion-models](diffusion-models.md).
