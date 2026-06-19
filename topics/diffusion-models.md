---
area: generative-models
---

# diffusion-models

Generative models that synthesize by reversing a noising process — including their **distilled
one-step** variants (SD-Turbo) and **flow / velocity-prediction** cousins (rectified flow, InstaFlow,
SwiftBrush-v2). The umbrella this DB hangs image/video generation and editing off of.

- [[2026-chordedit-one-step-low-energy-transport]] — one-step text-guided *editing* on distilled
  diffusion/flow backbones; unifies noise- and velocity-prediction parameterizations.
- [[2026-test-time-gradient-guidance-flow-policies-rl]] — **QGF**: *guidance* of a flow policy at
  test time, but the guide is a learned value critic (∇Q) instead of text/inpainting — diffusion
  classifier-guidance ported into RL. Shares the one-step-denoised-estimate guidance template with
  [[2025-real-time-chunking-action-flow-policies]] and ChordEdit.

_(Flow-matching / rectified-flow can get its own slug once a second such paper arrives; folded here for now.
Guidance — classifier/reconstruction/value — is becoming the recurring thread across these notes.)_
