---
area: language-models
---

# Test-Time Scaling

Spending more *compute at inference* — longer reasoning, more samples, or search — to improve
results, treated as an axis distinct from scaling model parameters or training data.

## Papers
- [SimpleTES: A New Scaling Axis for Open-ended Discovery (2026)](../papers/2026-simpletes-scaling-axis-open-ended-discovery.md) — scales test-time *search* (not CoT length) via three knobs C·L·K + an evaluator; a weak model + big search budget beats a strong model alone.
- [[2026-training-reasoning-models-simulation-real-robots]] — PEAR exposes a robot-control version of
  reasoning-effort scaling: xhigh thinking solves far more LIBERO tasks than low effort, but each
  robot move costs seconds of generated chain-of-thought.
- [[2026-flashrobo-realtime-reasoning-policy]] — **FlashRobo**: the other direction of the same
  axis. A success-gated length reward shortens PEAR's traces, and only charges length once the
  scene is mostly solved. The tail (mean 1.36k tokens, median 454) is still unbounded per decision.
- [[2026-envisioning-agentic-robotics]] — argues robotics needs **capped scaling**: better decisions
  under physical deadlines, not merely more deliberation; evaluation should report deadlines,
  observation age, and paused-vs-live execution.

Note a phrase collision: [QGF (2026)](../papers/2026-test-time-gradient-guidance-flow-policies-rl.md)
is also "test-time" but means gradient-guiding an RL flow policy — different mechanism, not search.
See also [scaling-laws](scaling-laws.md), [llm](llm.md), [open-ended-discovery](open-ended-discovery.md), [robot-use-agents](robot-use-agents.md), [agentic-robotics](agentic-robotics.md).
