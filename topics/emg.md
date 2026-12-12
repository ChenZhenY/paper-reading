---
area: robotics
---

# emg

Surface electromyography (sEMG): inferring intended/exerted muscle activity from skin-surface
biopotentials, used here as a **wearable input** for robot learning and human force sensing.
Bipolar electrodes + low-noise biopotential front-ends (e.g. ADS1299); accuracy hinges on
electrode **placement over the right muscles** (not just channel count) and on per-user calibration.

## Papers
- [[2026-forceband-learning-forceful-manipulation-semg]] — wrist sEMG+IMU band that regresses
  per-finger contact force; anatomically-guided 7+1 electrode layout beats even spacing.

_First note in this area — a wearable-sensing corner of the robotics data-scaling story
(cf. [human-video](human-video.md), [force-sensing](force-sensing.md))._

See also [[2026-contact-grounded-policy-visuotactile]] (CGP) — **not** an EMG paper, but the robot-side,
tactile counterpart to ForceBand: it *grounds* contact for control rather than *sensing* force on the
human for labels.
