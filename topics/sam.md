---
area: generative-models
---

# sam

The Segment Anything Model family of vision foundation models — SAM / SAM 3 (promptable
segmentation) and **SAM 3D** (occlusion-robust image-to-3D *generative* reconstruction). Filed under
generative-models for SAM 3D's generative nature; could move to a vision/foundation-model area later.

- [[2026-do-as-i-do-dexterous-manipulation-data]] — uses SAM 3 for hand/object masks and repurposes
  SAM 3D into a temporally-coherent video tracker by fixing the anchor shape and guiding its
  flow-matching sampler to resample per-frame pose.
- [[2025-novaflow-zero-shot-manipulation-actionable-flow]] — uses Grounded-SAM2 to ground/segment the
  manipulated object before 3D point-tracking its [object-flow](object-flow.md).

_Two notes; here SAM is a perception building block (masks/grounding), not the contribution._
