---
area: robotics
---

# tactile-sensing

Using tactile sensors — vision-based fingertip sensors (e.g. Digit360) or dense taxel arrays — as a
**policy input** reporting local contact/deformation. Distinct from
[force-sensing](force-sensing.md), which reduces contact to a *scalar force measured for labels*;
here the spatially-rich tactile signal is consumed directly (often compressed to a latent) to drive
control.

## Papers
- [[2026-touchwam-tactile-dexterous-world-action]] — **TouchWAM**: one encoder writes images, deformation, and force onto 67 regions; the world-action model predicts that latent, and a reflex corrects the chunk when measurement leaves the prediction.
- [[2026-tactx-shared-tactile-representations]] *(queued)* — **TACTX**: paired contacts align resistive,
  magnetic, and vision-based sensors in one latent, for zero-shot cross-sensor policies.
- [[2026-contact-grounded-policy-visuotactile]] — **CGP**: a visuotactile diffusion policy predicts
  the coupled state+tactile trajectory, then a learned map turns predicted tactile into a
  compliance-controller reference so the contact is physically realizable.

See also [force-sensing](force-sensing.md) · [compliance-control](compliance-control.md) · [contact-rich-manipulation](contact-rich-manipulation.md) · [tactile-simulation](tactile-simulation.md), which is where the gel image would be generated · [proprioception](proprioception.md) ([[2026-blind-proprioceptive-assembly]]: the claim that last-mile assembly does not need this sensor).
