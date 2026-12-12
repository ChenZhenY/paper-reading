---
area: language-models
---

# Large Language Models (LLM)

Transformer language models at scale — their training, scaling behavior, and capabilities.

## Papers
- [Training Compute-Optimal LLMs / Chinchilla (2022)](../papers/2022-training-compute-optimal-chinchilla.md) — how to split a compute budget between model size and tokens; shows most large models are badly undertrained.
- [Overtrained LMs Are Harder to Fine-Tune (2025)](../papers/2025-overtrained-language-models-harder-finetune.md) — more pre-training eventually *hurts* downstream fine-tuning; pre-training loss isn't a sufficient statistic for post-training quality.
- [SimpleTES: A New Scaling Axis for Open-ended Discovery (2026)](../papers/2026-simpletes-scaling-axis-open-ended-discovery.md) — an open-source 120B model in a scaled test-time search loop reaches discovery SOTA; argues loop-scaling can substitute for model scale.
- [[2026-unbundling-multimodal-vision-encoding]] — shows a VLM can learn visual understanding without a separately pretrained encoder; what matters is reserving vision-specific parameters inside or before the language backbone.
- [[2026-training-reasoning-models-simulation-real-robots]] — post-trains a 27B reasoning LM into a robot-use agent, keeping math/code/vision benchmarks intact while adding language-driven robot control.

See also [scaling-laws](scaling-laws.md), [fine-tuning](fine-tuning.md), [test-time-scaling](test-time-scaling.md), [open-ended-discovery](open-ended-discovery.md), [multimodal-vision](multimodal-vision.md), [robot-use-agents](robot-use-agents.md).
