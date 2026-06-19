---
title: "Do as I Do: Dexterous Manipulation Data from Everyday Human Videos"
short: "Do as I Do"
authors: [Bhawna Paliwal, Haritheja Etukuru, William Liang, Pieter Abbeel, Nur Muhammad Mahi Shafiullah, Jitendra Malik]
year: 2026
venue: preprint
summary: "Extracts hand+object from RGB video, then SPIDER/MPPI-retargets actions; novelty: repurposing SAM 3D as a video tracker via flow-sampler guidance, fixing anchor shape, resampling per-frame pose."
url: https://arxiv.org/abs/2606.19333
pdf: https://arxiv.org/pdf/2606.19333
html: https://arxiv.org/html/2606.19333v1
topics: [retargeting, human-video, mppi, sam]
status: skimmed
rating:
related: []
added: 2026-06-18
---

# Do as I Do: Dexterous Manipulation Data from Everyday Human Videos

## Key insights
Turn everyday monocular RGB human videos into executable dexterous-hand data. Idea-wise the pipeline is mostly off-the-shelf: extract the **hand** (HaWoR) and **object** (SAM 3 + MoGe + SAM 3D), then **retarget** the motion into robot actions with SPIDER-style MPPI sampling optimization *in simulation*. The novelty is an inference-time **update to SAM 3D** ([S3.SS1](https://arxiv.org/html/2606.19333v1#S3.SS1)): a single-image image-to-3D generator is turned into a temporally-coherent video tracker by *fixing the object shape* at an anchor frame and resampling only the per-frame 6-DoF pose — guided toward the previous frame — so tracking becomes *guided generation*, not regression, with no retraining.

## Implementation & results
SAM 3D tracking blends each flow Euler step toward target interpolants (shape→anchor, pose→previous frame), with adaptive pose-guidance from 2D point-track rotation and SE(3)-clustering + mask-IoU candidate selection (~30× faster than log-density ranking) ([Eq. 1](https://arxiv.org/html/2606.19333v1#S3.E1)). Retargeting adds warmup, force-perturbation, and a transition reward atop SPIDER's annealed MPPI to survive noisy references. Results: SOTA on DexYCB/HOI4D; 67% human preference vs FoundationPose in-the-wild; retargeting success 25%→71% (reconstructed refs), 72%→81% (OakInk2) ([S4.T3](https://arxiv.org/html/2606.19333v1#S4.T3)); 500 verified trajectories, 10 deployed on real bimanual Sharpa Wave hands.

## How this relates to what I've read
**Contribution type:** a *new system* — to the authors' knowledge the first internet-video→real dexterous-hand pipeline. The pieces are largely assembled from existing foundation models (HaWoR for the hand; SAM 3 + MoGe + SAM 3D for the object) plus SPIDER's MPPI retargeting; the engineering novelty is the inference-time **SAM 3D tracking update** (fix the anchor shape, resample per-frame pose) and the three retargeting robustifications (warmup / force-perturbation / transition-reward).

This opens a **new corner** of the DB with no close neighbour. The existing manipulation notes ([[2022-search-based-task-planning-learned-skill-effect]], [[2020-deep-affordance-foresight-planning-through]], …) are about *planning and skill models*, not *generating data from human video*; the rest of the DB is policy execution, world models, and LLMs. So this is a topical newcomer — hence the new slugs [[retargeting]], [[human-video]], [[mppi]], [[sam]]. (The SAM 3D tracker does condition a flow model by guidance at inference, which superficially echoes the flow-policy notes — but that's a shared *mechanism*, not a real relation; the substance here is reconstruction + retargeting, not test-time policy steering.)

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Critical — is the core decomposition clean?** The trick rests on "shape and pose share the same latent space," so you can anchor shape and resample only pose. Does anchoring shape at one frame silently cap pose accuracy as viewpoint/appearance drift away from the anchor — and is the α-blend toward the previous pose a principled conditional or just a *stale-prior bias* that quietly drags each frame toward the last good one?
- [ ] **Critical / scaling (Sutton) — scaffolding or glue?** Retargeting gains come mostly from *warmup* (25→66%), plus two more hand-designed tricks (perturbation, transition reward). General method or task-specific scaffolding that won't scale? And does the 4% clip-survival / 20× filtering penalty leave "scale data by watching humans" actually cheaper than teleoperation?
- [ ] **Critical — does the metric predict the goal?** Success is a *kinematic* threshold (E_pos<0.1 m, E_rot<0.5 rad) in *simulation*; only 10 tasks reach a real robot, with manually aligned initial pose. How much does sim-tracking success tell you about real dexterous *task* success?
- [ ] **Creative — what would you do next?** The SAM 3D update turns a single-image generator into a tracker by anchoring shape and guiding per-frame pose. Does the same recipe extend to *articulated/deformable* objects, multi-object scenes, or other single-image 3D generators — i.e. is "guided per-frame resampling of a frozen generator" a general way to buy temporal coherence, or does it break the moment shape genuinely changes within a clip?
- [ ] **Goal-driven — your contact-rich agenda.** The reconstructed reference is *contact-free kinematic state*; retargeting *invents* the actions/forces in sim — commanded ≠ achieved once contact enters. Does dynamics-aware MPPI retargeting actually *close* that gap, or just relocate it into the simulator's contact model — and is sim-inferred contact a usable training label for the manipulation you care about?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
2026-06-18 — Ingested via `/read-paper` (effort med). Source: fetched arXiv abs (title/authors/venue confirmed — Paliwal, Etukuru, Liang, Abbeel, Shafiullah, Malik; submitted 17 Jun 2026, cs.RO; preprint) + HTML https://arxiv.org/html/2606.19333v1 (renders; used for S3/S4 + Eq./Table anchors). No code repo released; project page https://do-as-i-do.com/ (videos). Hand platform: 22-DoF Sharpa Wave + UR3e, 50 Hz. No high-effort related-work search run.

**Marginal-distribution question (asked at ingest).** The passage's "marginalize over all possible poses" = forming the conditional `p_θ(x^p | x^s=x̄^s, c)` *exactly* would require the shape marginal `p_θ(x̄^s|c) = ∫ p_θ(x̄^s, x^p|c) dx^p`, i.e. integrating the implicit joint density over the entire continuous 6-DoF SE(3) pose space — the normalizer that proper Bayesian conditioning needs. Intractable here because (a) the joint is defined only *implicitly* by SAM 3D's flow-matching velocity field (no closed-form normalized density), and (b) the space is continuous 6-DoF behind a huge network. **Fix:** skip the integral entirely — do training-free *guided sampling*. Integrate the ODE `ẋ=v_θ(x_t,t,c)` and at each Euler step blend the free update toward target interpolants (shape→anchor x̄^s, pose→previous x^p_{k-1}); since a flow model's partially-noised target at time t is just its interpolant `z_ref(t)=(1−t)ε+t·x_target` on the model's own probability path, nudging toward it conditions the sample without ever evaluating or integrating a density (Eq. 1). A second intractable density — ranking the N stochastic pose candidates by conditional log-density — is likewise dodged via SE(3) clustering + consensus + mask-IoU (~30× faster, [S4.SS2](https://arxiv.org/html/2606.19333v1#S4.SS2)).

2026-06-18 (clarification, from chat) — **Why marginalize at all / why not just pick one shape?** Marginalizing is *not* about choosing the shape — you do just pick one: a good SAM 3D sample at the anchor frame, `x̄^s`. The integral is the price of the *next* step — getting a per-frame pose consistent with that fixed shape. SAM 3D is a *joint* sampler `p_θ(x^s, x^p | c)`, so querying "pose given shape = x̄^s" means forming the conditional `p_θ(x^p | x̄^s, c) = p_θ(x̄^s, x^p | c) / p_θ(x̄^s | c)`, whose normalizer `p_θ(x̄^s | c) = ∫ p_θ(x̄^s, x^p | c) dx^p` is the pose marginal. You can't skip it because (1) picking shape+pose *independently per frame* is the rejected naive baseline (different mesh + jittery pose each frame), and (2) a flow model only gives a velocity field to *sample*, not a cheap density to evaluate/normalize — so exact conditioning is unavailable, hence guidance. Their fix realizes the "just pick one shape" intuition operationally: they can't hard-clamp shape (shape & pose are denoised jointly by one net), so they *softly re-inject* the anchor shape every Euler step (the `α_s` blend, Eq. 1) while pose drifts toward the previous frame — "fix shape, sample a coherent pose" by steering, not normalization.
