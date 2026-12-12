---
area: vision
---

# visual-representations

Vision foundation encoders (DINOv2, SigLIP, MAE, …) and what their features encode — and how that
can be *controlled*. The question here is representation-level: what does the backbone attend to
and organize its embedding space around, independent of any downstream head or policy.

## Papers
- [[2026-steerable-visual-representations-steervit]] — **SteerViT**: text injected into a frozen ViT
  via zero-init gated cross-attention (patch tokens query text), trained only with patch-level
  referential segmentation; the prompt reorganizes both local features and the untrained CLS. Key
  transferable result: late fusion matches on "which object" but collapses on fine-grained attributes.
- [[2026-unbundling-multimodal-vision-encoding]] — **Unbundling**: asks whether the separate vision
  encoder boundary is needed at all; finds early vision-only capacity inside the backbone can match a
  scratch encoder under matched lifetime compute.

Robotics consumers of these features: the conditioning thread —
[[2026-pi-0-7-steerable-generalist-robot-model]] (steers the policy, not the encoder),
[[2026-behavior-prompting-policy-demonstrations-as-prompts]], [[2026-zero-wam-in-context-world-action-modeling]].
[sam](sam.md) (currently under generative-models) is a candidate to migrate here via `/reorganize`._
