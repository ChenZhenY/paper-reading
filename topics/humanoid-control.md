---
area: robotics
---

# humanoid-control

Whole-body control of legged **humanoid** robots — coordinating legs, arms, and hands for balance,
locomotion, and loco-manipulation. Distinct from the table-top **arm** manipulation that dominates
the rest of this DB: the control problem is high-DoF, balance-constrained, and contact-underactuated,
and the dominant data source is human **motion capture** (retargeted to the robot) rather than
teleoperated arm demos. Naturally hierarchical — a high-level driver (planner, VLA, teleop) over a
fast low-level whole-body controller.

## Papers
- [[2025-sonic-supersizing-motion-tracking-humanoid]] — **SONIC**: scale [motion-tracking](motion-tracking.md)
  to a 42M-param generalist whole-body controller on a Unitree G1, and expose it through a single
  **FSQ motion-token interface** so gamepad / VR / video / a GR00T N1.5 VLA all drive the *same frozen*
  controller. First humanoid note here.

_(Filed under `robotics`. The interface idea connects this to [real-time-control](real-time-control.md)
— SONIC is the hierarchical-decoupling alternative to running one slow VLA at the control rate.)_
