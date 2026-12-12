---
title: "Unbundling Multimodal Vision Encoding"
short: "Unbundling"
authors: [Ellis Brown, Chris Hoang, Shengyi Qian, Shang-Wen Li, Mike Lewis, Marjan Ghazvininejad]
year: 2026
venue: arXiv preprint
summary: "Vision needs its own parameters, not its own pretraining or its own encoder."
url: https://unbundling.github.io/#prior
pdf: https://arxiv.org/pdf/2611.17334
html: https://arxiv.org/html/2611.17334
topics: [multimodal-vision, visual-representations, llm, scaling-laws]
status: skimmed
rating:
related: [2022-training-compute-optimal-chinchilla, 2025-overtrained-language-models-harder-finetune, 2026-steerable-visual-representations-steervit]
added: 2026-11-15
---

# Unbundling Multimodal Vision Encoding

## Key insights
Contribution: what does a VLM vision encoder actually buy? Not the pretrained visual prior, and not the pre-fusion boundary, but **dedicated vision-only capacity**. The smart abstraction is to factor the encoder into three separable choices: upstream visual prior, extra vision parameters, and where those parameters sit. That converts a messy recipe comparison into controlled interventions: from-scratch encoder, encoder-free, and in-fusion differ by one choice at a time. The surprising result is that early in-backbone vision-only modules recover the encoder's benefit while removing the serial encoder step.

## Implementation & results
They train all stages from scratch on common data, architecture, recipe, and matched **lifetime compute** ([§2](https://arxiv.org/html/2611.17334#S2)). Pretrained encoders improve ImageNet recognition but not VQA; encoder-free needs about 3x compute to match VQA; added backbone width/depth moves VQA by at most 0.4. A first-8-layer vision-only FFN branch matches the scratch encoder (45.0 vs 44.4), and in-fusion tracks scratch encoders across 0.6B-6.4B while removing the serial encoder latency ([§4](https://arxiv.org/html/2611.17334#S4), [§5.4](https://arxiv.org/html/2611.17334#S5.SS4), [§6](https://arxiv.org/html/2611.17334#S6)).

## How this relates to what I've read
**Contribution type: experimental unbundling / empirical design law.** It imports [[2022-training-compute-optimal-chinchilla]]'s core discipline: compare recipes under a fixed compute budget instead of treating one stage as free. It also rhymes with [[2025-overtrained-language-models-harder-finetune]]: upstream training quality is not a sufficient statistic for downstream adaptation; here, better ImageNet recognition from more encoder pretraining does not buy VQA ([§3](https://arxiv.org/html/2611.17334#S3)). Against [[2026-steerable-visual-representations-steervit]], this is the complementary architectural lesson: SteerViT asks how to condition a vision encoder's features; Unbundling asks whether the encoder boundary is needed at all. The shared answer is early visual processing matters, but this paper says the load-bearing object is reserved capacity, not a separately pretrained tower. The "time to first token" result makes the architectural point operational: in-fusion removes the encoder's serial latency ([§6](https://arxiv.org/html/2611.17334#S6)).

## 🟡 Your take (open)

**Initial take (Zhenyang, from prompt, 2026-11-15)** 🟢
- The most valuable part is the experimental design: abstracting capacity as either a transformer mixture / modality-specific module or a parameter delta, then separating it from prior and placement.
- The lifetime-compute accounting, from-scratch unified training, and chained controls are the right way to isolate modality effects.
- This is a strong paper for understanding what matters in modality information.

**Open prompts** (🟡 — mine to provoke, yours to answer):
- [ ] Critical: the conclusion leans on VQA and caption loss. Would the same "capacity, not prior" result hold for grounding-heavy embodied tasks where spatial precision, latency, and closed-loop robustness matter more than Cambrian-style QA?
- [ ] Creative: if dedicated capacity is the key, what is the smallest reusable unit: per-modality FFN branches, attention projections, LoRA/delta weights, or a routed MoE expert? Which abstraction would you steal for robot VLA experiments?
- [ ] Goal-driven: for your modality-information question, should force/tactile/proprioception get the same treatment: matched lifetime compute, same backbone, then vary prior vs dedicated capacity vs fusion placement?
- [ ] Scaling: the paper shows 0.6B-6.4B scaling, but does the result survive once data is no longer controlled and the external vision prior brings genuinely new images, as released SigLIP-style encoders do?

## Q&A log
- **2026-11-15 — ingested via `/read-paper` (effort: med).** Sources: project page (`https://unbundling.github.io/#prior`) and arXiv HTML (`https://arxiv.org/html/2611.17334`). The one-line `summary:` intentionally copies the website's technical conclusion. No code repository found in the project page or arXiv HTML fetch. Deep links used: controlled protocol [§2](https://arxiv.org/html/2611.17334#S2), prior/pretraining [§3](https://arxiv.org/html/2611.17334#S3), dedicated capacity [§4](https://arxiv.org/html/2611.17334#S4), placement/scale [§5.4](https://arxiv.org/html/2611.17334#S5.SS4), beyond lifetime compute / TTFT [§6](https://arxiv.org/html/2611.17334#S6).
