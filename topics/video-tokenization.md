---
area: generative-models
---

# video-tokenization

How video is turned into the **discrete or continuous tokens** a generative/world model consumes — and
how *few* tokens you can get away with. The central tension: pixel-reconstruction latents (VAEs) are
faithful but token-heavy; semantic/feature latents (frozen VFMs) are compact but lossy on appearance.
Token count drives world-model cost (params, FLOPs, context length), so compression *is* the scaling lever.

- [[2026-a-frame-is-worth-one-token]] — **DeltaTok**: the extreme point — encode the *inter-frame change*
  in DINOv3 features as **one continuous "delta" token per frame** (~1,024× fewer tokens at 512²),
  collapsing the spatio-temporal grid to a 1D temporal sequence. Bets semantic VFM features over a
  pixel-VAE latent so the downstream world model stays tiny.

_(First tokenizer note in the DB. A natural sibling slug if more arrive: discrete/VQ video tokenizers
vs continuous ones, and pixel-reconstruction vs feature-space targets — the axis this page is organized
around. Concurrent off-DB work to watch: "Planning in 8 Tokens" (discrete), streaming token variants.)_
