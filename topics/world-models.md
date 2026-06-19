---
area: generative-models
---

# world-models

Generative models that **predict future observations** — video / latent rollouts of "what happens next,"
optionally conditioned on actions. Spans pure video-prediction world models and **world-action models
(WAMs)** that jointly forecast futures *and* emit robot actions. (The WAM-flavoured notes are also tagged
[real-time-control](real-time-control.md) / [robotic-manipulation](robotic-manipulation.md), where the
deployment-latency synthesis lives; this page is the generative-modeling lens on the same papers.)

- [[2026-a-frame-is-worth-one-token]] — **DeltaTok / DeltaWorld**: the *efficiency* extreme — one delta
  token per frame in frozen DINOv3 feature space, next-token prediction + best-of-many. Pure video
  prediction (no actions yet); contrasts the cluster's diffusion-in-pixel/latent approaches on
  representation, generative method, and conditioning.
- [[2026-unified-4d-world-action-modeling]] — **X-WAM**: the *fidelity* extreme — full 4D (multi-view
  RGB-D + recon) world-action DiT with asynchronous denoising.
- [[2026-flash-wam-distillation-world-action-models]] — **Flash-WAM**: a joint video+action WAM made
  real-time by *modality-aware* consistency distillation.
- [[2026-f2f-ap-flow-to-future-async-policy]] — **F2F-AP**: a *narrow* world model — predict per-object
  flow (the future observation) to compensate control latency.

_The cluster spans a representation axis: maximally-compressed semantic future (DeltaTok) → object-flow
(F2F-AP) → full 4D pixels+geometry (X-WAM). Open thread: which fidelity actually serves **control**, and
whether a forward model belongs at runtime or only in training (see the real-time-control deep dive)._
