---
area: generative-models
---

# image-editing

Text-guided modification of a *given* image while preserving non-edited regions — as opposed to
generation from scratch. Training-free editors recast it as steering a pretrained generator's
trajectory rather than retraining.

- [[2026-chordedit-one-step-low-energy-transport]] — pushes editing to a *single* inference step via a
  low-energy optimal-transport control field; evaluated on PIE-bench.
