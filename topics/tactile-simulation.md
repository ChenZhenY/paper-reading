---
area: robotics
---

# tactile-simulation

Simulators that produce vision-based tactile signals — gel deformation, marker motion, RGB —
from contact. Distinct from [tactile-sensing](tactile-sensing.md), which consumes those signals
as a policy input.

## Papers
- [[2026-robotac-scalable-tactile-sensor-simulation]] *(queued)* — **RoboTac**: one elastomer
  contact state, then either a fast optical renderer or a reference-guided neural renderer.
- [[2025-taccel-gpu-tactile-simulation]] *(queued)* — **Taccel**: IPC + ABD on the GPU,
  robots and gel pads in thousands of parallel environments.

See also [tactile-sensing](tactile-sensing.md) · [contact-rich-manipulation](contact-rich-manipulation.md).
[[2026-blind-proprioceptive-assembly]]'s **mjfit** is the adjacent job — exact convex collision
geometry for assemblies, not gel rendering. CoACD/V-HACD/mesh-SDF fill the clearance; mjfit
preserves it.
