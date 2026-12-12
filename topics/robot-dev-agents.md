---
area: robotics
---

# robot-dev-agents

Frontier models that develop a robot skill — scene, simulator, teacher, and student policy —
and then leave the control loop. The deployed policy is a fast student. Distinct from
[robot-use-agents](robot-use-agents.md), where the frontier model decides the next action at
run time, and from [real-time-control](real-time-control.md), which speeds up a policy that is
already the thing being deployed.

## Papers
- [[2026-cleo-robot-use-to-robot-dev]] — **Cléo**: from one real observation, agentic real2sim,
  privileged-state demonstrations (controllers or RL), post-trained π0.5 at ~45 ms. Sim DAgger
  plus real rollouts that edit the simulator. Pickup is measured; the reactive and forceful
  skills are 1× videos.

See also [robot-use-agents](robot-use-agents.md) · [agentic-robotics](agentic-robotics.md) · [real-time-control](real-time-control.md).
