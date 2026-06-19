---
title: "Test-Time Gradient Guidance of Flow Policies in Reinforcement Learning"
short: "QGF"
authors: [Zhiyuan Zhou, Andy Peng, Charles Xu, Qiyang Li, Tobias Springenberg, Kevin Frans, Sergey Levine]
year: 2026
venue: preprint
summary: "Improves a flow policy with RL at test time — steer denoising by a separately-trained critic's gradient, with two crude approximations that beat the exact forms."
url: https://arxiv.org/abs/2606.11087
pdf: https://arxiv.org/pdf/2606.11087
html: https://arxiv.org/html/2606.11087
code: https://github.com/zhouzypaul/qgf
topics: [reinforcement-learning, diffusion-models]
status: skimmed
rating:
related: [2025-real-time-chunking-action-flow-policies, 2025-sail-faster-than-demonstration-imitation, 2026-chordedit-one-step-low-energy-transport]
added: 2026-06-10
---

# Test-Time Gradient Guidance of Flow Policies in Reinforcement Learning

## Key insights
Can you improve an expressive flow/diffusion policy with RL *without* unstable training-time
losses or back-propagating through the denoising chain? **QGF (Q-Guided Flow)** does policy
improvement entirely at **test time**: steer the BC reference flow's denoising with the gradient
of a *separately* trained critic Q ([Eq. 9](https://arxiv.org/html/2606.11087#S5.E9)). The real
contribution is *which approximations to make* — two deliberately **crude** ones that beat their
exact forms: (1) estimate the clean action with a **single Euler step** (â₁ = aₜ+(1−t)vθ), not
the full ODE; (2) **drop the Jacobian** (Ĵ=I). Both dodge querying Q on OOD noisy actions *and*
unstable BPTT — and, counter-intuitively, give the *lowest* gradient-noise variance.

## Implementation & results
Train a BC flow policy and a value critic separately; at inference add the ∇Q term to the
velocity field — no extra policy learning, works with any critic (incl. a TD-based QAM critic,
which QGF then *beats*). OGBench offline RL (20 tasks, 10 seeds): tops all prior *test-time* RL
methods by a wide margin and ~matches the best training-time baseline EDP
([Fig. 5](https://arxiv.org/html/2606.11087#S6.F5)). Best-of-N: QGF alone > BoN(4); QGF+BoN(4) ≈
BoN(16) at far lower FLOPs. Goal-conditioned (25 tasks): best as difficulty rises. **Scaling:**
~4× gain out to 3.2M params while training-time QAM plateaus/collapses
([Fig. 9](https://arxiv.org/html/2606.11087#S6.F9)). Ablations: exact-Jacobian and full-chain
variants both *worse*; QGF closely approaches the best-of-N oracle.

## How this relates to what I've read
**Contribution type:** a *new idea* — RL policy improvement done entirely at inference via
value-gradient guidance — with a *unification* flavor: it ports diffusion **classifier /
reconstruction guidance** into RL.

This is the **first RL / value-learning note** in the DB (new topic [[reinforcement-learning]]);
the existing flow-policy cluster is pure imitation (BC). The tightest neighbour is
[[2025-real-time-chunking-action-flow-policies]]: QGF's estimator is *mechanically RTC's
guidance* — a gradient correction to the velocity field computed on a **one-step denoised
estimate** (the ΠGDM/RTC template) — only the *target* differs (high-Q action vs frozen-prefix
action). Yet they sit at **opposite ends of the compute axis**: RTC and the whole real-time
cluster *spend less* test-time compute (hide latency, cut steps); QGF *spends more* (∇Q guidance +
best-of-N) to raise return. Same trick, inverted resource direction.

It also **goes beyond the demonstrator** like [[2025-sail-faster-than-demonstration-imitation]] —
but SAIL beats the demo on *execution speed*, QGF on *return* via a learned critic. And it echoes
[[2026-chordedit-one-step-low-energy-transport]]: both find that a **low-variance guidance signal**
is what makes one-/few-step flow guidance actually work (ChordEdit's chord field; QGF's
identity-Jacobian one-step estimate). ChordEdit's open prompt literally asked whether that
smoothing carries to flow *policies* — QGF is adjacent evidence that it does. (Not a manipulation
paper — OGBench is broad offline/goal-conditioned RL — so I tag RL+flow, not robotic-manipulation.)

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Critical — is "crude beats exact" fundamental or a critic artifact?** Dropping the Jacobian
  (Ĵ=I) and using one Euler step both *beat* their exact forms, credited to lower gradient-noise
  variance (Fig. 3). Real bias–variance win, or an artifact of noisy/under-trained OGBench critics?
  Would the exact Jacobian win the edge back with a better-calibrated critic, bigger nets, or
  lower-dim actions — i.e., does the approximation's advantage *shrink as the critic improves*? If
  so the headline inverts at scale (Sutton).
- [ ] **Critical — where's the ceiling?** Test-time guidance only reshapes the BC reference's
  *existing* support; it can't conjure actions the flow won't sample, and the ablation has QGF
  *approaching* — not exceeding — the reference's best-of-N oracle. How far past the demonstrator
  can ∇Q-guidance actually push before it walks off-distribution (the very OOD failure it avoids),
  and where does a training-time method that can *move* the policy's mass overtake it?
- [ ] **Creative — what next from here?** QGF is guidance-as-inference on a *frozen* policy +
  *frozen* critic. Which extension compounds: amortize the guided actions back into the policy
  (distill the guided sampler / a test-time→train-time loop), iterate critic+guidance online, or
  stack QGF on top of a *strong* policy instead of plain BC? Is test-time guidance a free booster on
  already-good policies, or only a crutch for weak ones?
- [ ] **Creative / cluster bridge — run it *with* RTC?** The estimator *is* RTC's guidance with a
  different target. On a real flow VLA ([[2026-pi-0-7-steerable-generalist-robot-model]]), could you
  run both terms in one denoising pass — RTC's frozen-prefix inpainting for real-time smoothness
  *plus* QGF's ∇Q term for improvement? Do value-guidance and chunk-boundary consistency cooperate
  or fight?
- [ ] **Goal-driven — for your faster-than-demo agenda.** You work on beating the demonstrator on
  *execution* ([[2025-sail-faster-than-demonstration-imitation]]); QGF beats it on *return* with a
  critic. Does test-time ∇Q-guidance survive *action-chunked, contact-rich* control, where the
  critic must value a whole chunk and contact makes Q jagged/discontinuous? Is "add a critic, guide
  at test time" a cheaper route to on-robot improvement than RL fine-tuning — or does the
  critic-quality bottleneck just relocate the problem?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
2026-06-10 — Ingested via `/read-paper` (effort med). Source: project page
https://q-guided-flow.github.io/ + arXiv HTML https://arxiv.org/html/2606.11087 (section
structure S3 prelim · S4 test-time guidance · S5 QGF · S6 experiments · S7 conclusion; Eq. 2
flow-matching, Eq. 9 estimator, Figs. 5/9). Title/authors/venue from project page: Zhou, Peng, Xu,
Q. Li, Springenberg, Frans, Levine (UC Berkeley + Physical Intelligence); arXiv 2606.11087,
preprint. Code https://github.com/zhouzypaul/qgf (not fetched — med effort). Note: project page and
HTML disagree on OGBench task arithmetic (both report 20 total; HTML also says "7 envs × 5 tasks");
used the consistent "20 tasks, 10 seeds." Figure→section anchors are best-effort from the structure
fetch. No high-effort related-work search run.

**AI reading notes (mine — *not* "Your take"):**
- **Pros:** Sutton-friendly direction — a *general* test-time-compute lever (gradient guidance +
  best-of-N) that *improves with model scale* exactly where training-time RL plateaus
  ([Fig. 9](https://arxiv.org/html/2606.11087#S6.F9)); training-free policy improvement that plugs
  onto any critic; and the honest ablations argue *against* the more sophisticated variants
  (exact Jacobian, full chain) — the right kind of negative result.
- **Cons:** the "crude beats exact" headline may be a critic-quality artifact (take prompt 1);
  OGBench is low-dim / single-step actions / offline — far from chunked, contact-rich control;
  guidance is bounded by the BC reference's support (can't escape what the flow already covers);
  *approaching* but not beating the best-of-N oracle suggests a real ceiling.
- **Strongest transferable nugget:** the **one-step denoised estimate + identity-Jacobian** recipe
  is the same gradient-correction template as RTC and the ΠGDM family — "guide the flow on its
  one-step denoised estimate, skip the Jacobian" now spans inpainting (RTC), editing (ChordEdit),
  and value-improvement (QGF). The *variance of the guidance signal* keeps being the thing that
  decides whether few-step guidance works.

2026-06-10 (go-deeper) — **Human's questions + take (theirs):** *"in general it looks a slim way
to use Q gradient as the guidance, and the approximation here seems interesting. How hard to learn
the Q function nicely tho? Why with the not-clean action it still works well?"* Bears on take-prompts
#1 (crude-beats-exact) and #2/#5 (ceiling + critic quality) — left open for them to close.

**AI analysis (mine — *not* "Your take"):** grounded in a targeted re-fetch of §4–§5 + App. D.
- **Identity Jacobian.** Exact reconstruction-guidance gradient is Jᵀ∇_{â₁}Q with
  J = ∂â₁/∂aₜ = I + (1−t)∂vθ/∂aₜ; QGF drops the 2nd term (Ĵ=I, [Eq. 9](https://arxiv.org/html/2606.11087#S5.E9)).
  The paper's justification is **purely empirical** (J "ill-behaved" b/c it differentiates through vθ;
  identity gives lower noise-sensitivity, [Fig. 3/4](https://arxiv.org/html/2606.11087#S6)); it does *not*
  cite the ΠGDM/DPS/reconstruction-guidance lineage it sits in. *Makes sense as a stable default:*
  J→I **exactly** as t→1, and the dropped (1−t)∂vθ/∂aₜ term is both largest and noisiest *early*
  (network Jacobian ill-conditioned), while ∇_{â₁}Q already carries the ascent **direction** and the
  aₜ/â₁ spaces are near-aligned. *Suspicious as a universal truth:* "identity is strictly **better**
  than exact" is empirical and likely **critic-dependent** — a jagged offline-RL Q makes ∂vθ/∂aₜ
  amplify noise (identity wins); a smooth, well-calibrated Q should let the exact term help again.
  So prompt #1's headline probably inverts with critic quality.
- **Why the "not-clean" one-step action works (the subtle bit).** Deliberate looseness *is* the point.
  Full ODE rollout lands â₁ back on the **BC data manifold** → forbids improvement (locks to imitation);
  the one-step extrapolation is clean *enough* that Q's gradient is roughly meaningful (vs raw noisy aₜ
  = OOD, where "the gradient of the Q-function [need not] be correct far from training data") but loose
  *enough* to **deviate** toward higher-value modes (paper: "enables better mode selection"). Perfectly
  clean would defeat the purpose.
- **How hard to learn Q nicely (the binding constraint — the human's instinct is right).** Critic = IQL
  (in-sample value learning; hard-but-tractable on OGBench). The real bar isn't value accuracy on data —
  it's trustworthy **gradients slightly off the data manifold**, exactly where guidance pushes and where
  the paper concedes critics overestimate (App. D: a naive OOD-gradient variant exploits this, drifting
  farthest from data/oracle). QGF copes **structurally, not via a better Q**: slim guidance on a near-clean
  estimate stays near support, so Q need only be locally correct. Hence **slim guidance ⟺ weak Q-quality
  requirement ⟺ bounded improvement** (approaches, doesn't beat, the best-of-N oracle — prompt #2). The
  slimness buys robustness *and* imposes the ceiling; you can't get one without the other.
