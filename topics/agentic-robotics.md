---
area: robotics
---

# Agentic Robotics

Robotic systems organized around an agent that interprets user intent, selects skills/tools, acts
through the body, verifies physical outcomes, and adapts under real-world deadlines and constraints.

## Papers
- [[2026-envisioning-agentic-robotics]] — **Agentic Robotics**: proposes an S2/S1/S0 framework, an
  embodied-S2 evaluation profile, live-world/deadline reporting, and a ladder from primitives to
  tasks, workflows, and standing roles.
- [[2026-training-reasoning-models-simulation-real-robots]] — **PEAR**: a concrete robot-use agent
  where a reasoning LM observes robot state/cameras and emits text actions after simulation-only RL.
- [[2026-cleo-robot-use-to-robot-dev]] — **Cléo**: takes the roadmap's "don't pause the world for
  S2" claim literally at deploy time. The frontier model builds the stack in sim; a ~45 ms student
  runs the robot. See [robot-dev-agents](robot-dev-agents.md).

See also [robot-use-agents](robot-use-agents.md), [robot-dev-agents](robot-dev-agents.md), [real-time-control](real-time-control.md), [test-time-scaling](test-time-scaling.md), [robotic-manipulation](robotic-manipulation.md).
