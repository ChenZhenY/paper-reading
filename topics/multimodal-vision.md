---
area: vision
---

# Multimodal Vision

How vision-specific information enters multimodal language models: separate encoders, in-backbone
vision modules, modality-specific capacity, fusion placement, and the compute/data accounting around
those choices.

## Papers
- [[2026-unbundling-multimodal-vision-encoding]] — **Unbundling**: separates visual prior, dedicated
  vision capacity, and pre-fusion placement under matched lifetime compute; finds capacity is the
  load-bearing ingredient, while pretraining and a separate encoder are optional.

See also [visual-representations](visual-representations.md), [llm](llm.md), [scaling-laws](scaling-laws.md).
