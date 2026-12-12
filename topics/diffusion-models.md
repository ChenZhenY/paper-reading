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
- [[2026-touchwam-tactile-dexterous-world-action]] — **TouchWAM**: flow-matching video, action, and tactile latents in three streams; the tactile stream can be absent, and a separate reflex reads the residual at control rate.
- [[2026-contact-grounded-policy-visuotactile]] — **CGP**: a diffusion policy that predicts a
  *coupled state+tactile* trajectory (tactile VAE-compressed to a latent), then inverts predicted
  tactile into a compliance-controller reference — diffusion as a visuotactile action generator
  grounded in a low-level controller. See [tactile-sensing](tactile-sensing.md) · [compliance-control](compliance-control.md).
- [[2026-behavior-prompting-policy-demonstrations-as-prompts]] — **BPP**: a Diffusion Policy (CNN+FiLM)
  action decoder made *steerable by a demonstration* — a downsampled, per-chunk-pooled demo conditions the
  denoiser so one in-context prompt names an unseen task. The conditioning-signal cousin of
  [[2026-pi-0-7-steerable-generalist-robot-model]]. See [in-context-learning](in-context-learning.md).
- [[2026-zero-wam-in-context-world-action-modeling]] — **Zero-WAM**: a causal flow-matching
  video-action DiT (LingBot-VA/Wan-2.2 stack) whose *conditioning* is an in-context human video;
  adds auxiliary strided-future denoising heads (IFP) so the backbone can't shortcut past the prompt.
  The WAM sibling of [[2026-flash-wam-distillation-world-action-models]] and
  [[2026-unified-4d-world-action-modeling]], aimed at generalization instead of latency.
- [[2025-mimic-video-video-action-models]] — **mimic-video**: two CFM models on *decoupled flow times* —
  a frozen video DiT's hidden states (at video flow time τ_v, best = pure noise) condition a flow-matching
  action decoder. A fourth coupling pattern: feature hand-off, no joint denoising.
- [[2026-dit4dit-jointly-modeling-video-actions]] — **DiT4DiT**: the same feature hand-off made *jointly
  trained* — a tri-timestep (τ_v, τ_f, τ_a) dual flow-matching loss lets action gradients shape the video
  DiT's features.
- [[2025-cascaded-diffusion-neural-motion-planning]] — **CDM-Plan**: diffusion as a *motion planner*,
  not a policy. Couples two models **coarse-to-fine** — a fine level denoises a dense trajectory
  conditioned on the coarse level's interpolated output, robustified by *conditioning augmentation*
  (noised coarse references), the cascaded-image-diffusion trick ported to planning. A third coupling
  pattern alongside RTC's inpainting and QGF's value-gradient guidance. See [motion-planning](motion-planning.md).

_(Flow-matching / rectified-flow can get its own slug once a second such paper arrives; folded here for now.
Two recurring threads now: **guidance** — classifier/reconstruction/value — and **how coupled diffusion models
talk to each other**: inpainting (RTC), value gradients (QGF), cascade-conditioning (CDM-Plan).)_
