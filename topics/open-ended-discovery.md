---
area: language-models
---

# Open-ended Discovery

LLM-driven discovery of solutions to problems with no fixed answer set — algorithms, GPU kernels,
math constructions, circuit compilations — typically guided by an automatic evaluator and a search
loop.

## Papers
- [SimpleTES: A New Scaling Axis for Open-ended Discovery (2026)](../papers/2026-simpletes-scaling-axis-open-ended-discovery.md) — casts discovery as scalable propose-evaluate-refine search (C·L·K) scored by an evaluator; SOTA on 20/21 problems in six domains with an open-source 120B model.

SimpleTES runs *homogeneous racing chains*, contrasting with role-divided multi-agent systems.
Nearest external kin (not yet noted): AlphaEvolve, FunSearch, TTT-Discover.
See also [test-time-scaling](test-time-scaling.md), [llm](llm.md), [scaling-laws](scaling-laws.md).
