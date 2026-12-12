---
area: robotics
---

# action-chunking

Predicting a sequence of actions and executing a prefix open-loop — the dominant execution scheme in
imitation-learned manipulation, and the mechanism the [real-time-control](real-time-control.md) cluster
engineers around. This topic collects work on *why/whether* chunking helps, as opposed to systems that
assume it and optimize its execution.

## Papers
- [[2026-why-action-chunking-improves-behavioral-cloning]] — **WhyChunk** (UCB): chunking = non-Markovian
  expressivity + past-conditioning + implicit ensembling; delayed policies and randomized-delay ensembles
  match it *without* executing chunks.
- [[2026-revisiting-open-loop-execution-robotics]] — **LongCtx** (MIT): open-loop mainly lets short-context
  policies imitate non-Markovian demos; with enough context + data, fully closed-loop reactive policies win.
