---
area: robotics
---

# force-sensing

Measuring or estimating contact/interaction forces — on the robot, on a tool, or on the human
hand — as a signal for manipulation. Distinct from
[contact-rich-manipulation](contact-rich-manipulation.md), which *controls* force. Here the force
is **sensed**: either to label demonstrations, or to return a calibrated quantity a policy or
frozen model can read.

## Papers
- [[2026-forceband-learning-forceful-manipulation-semg]] — estimates per-finger fingertip force
  from sEMG+IMU; transparent gel finger-cots provide FSR ground truth without occluding the hand.
- [[2026-forceharness-turning-force-into-action]] — **ForceHarness**: sensorless joint-torque wrench,
  tared at rest, returned to a frozen model as mass / friction / stiffness / advance with uncertainty.

See also [contact-rich-manipulation](contact-rich-manipulation.md) · [emg](emg.md) · [tactile-sensing](tactile-sensing.md).
[[2026-contact-grounded-policy-visuotactile]] (CGP) is the tactile/control counterpart: it consumes
rich tactile feedback to *ground* a policy's actions in a controller, rather than reducing contact to
a scalar force measured for labels.
[[2026-blind-proprioceptive-assembly]] never estimates a wrench at all: joint history *is* the
contact channel (see [proprioception](proprioception.md)).
