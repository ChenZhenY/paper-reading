---
area: robotics
---

# non-markovian

Demonstrations and policies whose actions depend on more than the current observation — hidden plans,
latent timers, pauses at decision boundaries, delayed reactions. Expert non-Markovianity is the leading
explanation (2026) for why [action-chunking](action-chunking.md) helps behavioral cloning, and long-context
policies are the emerging answer to imitating it closed-loop.

## Papers
- [[2026-why-action-chunking-improves-behavioral-cloning]] — humans pause at decision boundaries; a delayed
  policy π(a_t|o_{t−k}) captures the resulting non-Markovian structure as well as a chunk does.
- [[2026-revisiting-open-loop-execution-robotics]] — *constructs* matched Markovian vs non-Markovian scripted
  experts (hidden latent plans, sticky FSM timers, alignment loops — hidden state, not just delay) to isolate
  the mechanism.
