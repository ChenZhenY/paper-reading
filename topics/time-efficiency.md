---
area: robotics
---

# time-efficiency

Scoring robot learning by wall-clock time from power-on — demonstration collection, offline
training, idle GPU, retraining rounds, and deployment lag — rather than by samples or online
steps alone. Distinct from [real-time-control](real-time-control.md), which makes an already
trained policy fast enough to run.

## Papers
- [[2026-live-imitation-robot-learning-minutes]] — **Live Imitation**: the objective is policy
  lag. A diffusion policy trains from random weights while the operator intervenes, and the same
  two GPUs serve weights a median of 115 ms old. Human actions on successful episodes are the
  imitation data; offline demos dilute them.

See also [real-time-control](real-time-control.md) · [robotic-manipulation](robotic-manipulation.md).
