---
area: robotics
---

# Robot-Use Agents

Reasoning models that use robots as interactive tools: observe images/state, think in language, and
emit robot actions directly, analogous to computer-use agents but grounded through robot controllers.

## Papers
- [[2026-training-reasoning-models-simulation-real-robots]] — **PEAR**: post-trains a 27B reasoning
  model with simulation-only Robot-Use RL so it writes JSON end-effector poses from camera/state
  context, transferring to a real dual-arm robot without demonstrations.
- [[2026-flashrobo-realtime-reasoning-policy]] — **FlashRobo**: the same PEAR-27B policy, with a
  success-gated length reward (3.23k→1.36k tokens per LIBERO decision) and PEAR's megakernel
  split across two GPUs. Versus PEAR's published accelerated stack the factor is 3.4×, not 14×.
- [[2026-envisioning-agentic-robotics]] — **Agentic Robotics**: supplies the broader S2/S1/S0 frame
  for robot-use agents, separating the reasoning agent, callable skills/tools, body control, and
  evidence-based verification.
- [[2026-forceharness-turning-force-into-action]] — **ForceHarness**: the model stays in the episode
  and calls tools, but force closure is a self-terminating primitive beneath it. The contrast with
  leaving the loop entirely is [robot-dev-agents](robot-dev-agents.md).

See also [agentic-robotics](agentic-robotics.md), [robot-dev-agents](robot-dev-agents.md), [reinforcement-learning](reinforcement-learning.md), [robotic-manipulation](robotic-manipulation.md), [llm](llm.md), [test-time-scaling](test-time-scaling.md).
