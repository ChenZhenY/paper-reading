---
area: robotics
---

# real-time-control

Running *learned* visuomotor policies — VLAs, flow/diffusion policies, imitation-learning policies, and
**world-action models** — fast enough for closed-loop control, when the generative model is too slow to run
synchronously at the control rate. Recurring techniques: **action chunking**, **asynchronous inference**
(generate the next chunk while executing the current), **faster-than-demonstration** re-timing,
**distillation**, and full-stack deployment engineering. Tightly coupled to world-action models (WAMs) —
policies that jointly predict future observations *and* actions, and are heavier still.

## Papers

**Seeds (the execution problem)**
- [[2025-real-time-chunking-action-flow-policies]] — **RTC**, the hub of this cluster (47+ citations). Training-free async execution: freeze the action prefix latency guarantees, *inpaint* the suffix. Any diffusion/flow VLA.
- [[2025-sail-faster-than-demonstration-imitation]] — **SAIL**: faster-than-demo execution of IL policies (consistency-preserving inference, controller-invariant tracking, speed modulation, latency scheduling).
- [[2026-realtime-vla-v2-fast-smooth-accurate]] — full-stack *systems* recipe (calibration + QP/MPC + learned optimal speed) to run a trained VLA fast on real hardware.

**World-action models — carry RTC's async idea into joint world+action prediction**
- [[2026-touchwam-tactile-dexterous-world-action]] — **TouchWAM**: executes 16 of 32 actions under RTC, skips video decode, and between replans a tactile reflex rewrites the rest of the chunk when measured touch leaves the prediction (gate ~67 ms after a push).
- [[2026-flash-wam-distillation-world-action-models]] — **Flash-WAM**: modality-aware distillation (video vs action streams distilled differently, matched to each modality's SNR) → ~23× speedup.
- [[2026-unified-4d-world-action-modeling]] — **X-WAM**: 4D (multi-view RGB-D + recon) world-action DiT; *asynchronous noise sampling* decodes actions in ~5 steps while video uses 25.
- [[2026-f2f-ap-flow-to-future-async-policy]] — **F2F-AP**: predict the *future observation* (per-object flow) the robot will face, condition an async policy on it — attacks the stale-world problem RTC's action-only smoothing can't.

**RTC extensions / the policies it serves**
- [[2026-action-prior-denoising-smooth-rtc]] — "soft RTC": push graded per-token conditioning into *training* to smooth chunk-boundary jerk without deploy-time guidance.
- [[2026-pi-0-7-steerable-generalist-robot-model]] — **π₀.₇**: ~5B flow-matching generalist VLA (deploys via RTC); steerability from rich context conditioning, not new architecture.

**The hierarchical-decoupling alternative (sidesteps the problem instead of hiding latency)**
- [[2025-sonic-supersizing-motion-tracking-humanoid]] — **SONIC** ([humanoid-control](humanoid-control.md)):
  don't run the slow VLA at the control rate at all. A fast *frozen* RL [motion-tracking](motion-tracking.md)
  controller runs reactively; the slow VLA only emits low-rate **FSQ motion tokens** into the controller's
  learned interface. No chunk seams, no stale frames — the maximal-commitment, pure-action, no-world-rollout
  extreme of the action/observation axis below.
- [[2026-envisioning-agentic-robotics]] — **Agentic Robotics**: reframes the cluster's latency problem
  as an evaluation requirement: keep world time running during inference, report observation age and
  deadlines, and separate model capability from complete closed-loop system performance.
- [[2026-flashrobo-realtime-reasoning-policy]] — **FlashRobo**: keeps PEAR's text-pose policy
  and shortens its chain of thought. Median LIBERO rate 0.53→1.37 Hz. One decision is still one pose.
- [[2026-live-imitation-robot-learning-minutes]] — **Live Imitation**: train and serve on the
  same GPUs during collection, so the weights under correction are a median of 115 ms old. The
  score is minutes from power-on. See [time-efficiency](time-efficiency.md).
- [[2026-cleo-robot-use-to-robot-dev]] — **Cléo**: does not speed the frontier model up. It amortizes
  that model into a post-trained π0.5 (~45 ms) and removes it from the loop. The slow search happens
  in sim, with privileged state.

## Reading synthesis — open problems & the unique WAM challenges
*(AI synthesis across the cluster — not the human's take; the per-note 🟡 prompts are still open.)*

1. **The action/observation asymmetry — the load-bearing insight.** RTC is safe because a *committed action* is ground truth: you can freeze it. A *predicted observation* is a hallucination that compounds error. A WAM cannot "freeze" a partially-executed world rollout — so the very trick that makes real-time chunking work is action-only.
2. **Branch desynchronization.** When the world and action branches are accelerated at different rates (X-WAM's async noise sampling, Flash-WAM's per-modality distillation), an action committed early can be inconsistent with the high-fidelity world the slow branch lands on. Matching train/inference distributions reduces but does not remove this.
3. **Self-defeating staleness.** Faster dynamics demand more look-ahead, yet the predicted future decays fastest exactly then (F2F-AP). Real-time stacks must budget for stale *rollouts*, not just stale *frames* (Realtime-VLA V2).
4. **Distillation hollows the world branch.** Compression for speed can degrade world-prediction more than the action head — and nobody measures it (Flash-WAM reports action success, no FVD/world-fidelity). Is the fast model still a WAM, or a policy with a vestigial video head?
5. **Compute, not just latency.** Async tricks hide latency but do not cut FLOPs; a WAM must also imagine futures inside one control period, trading speed against rollout depth.
6. **Evaluation immaturity.** Quasi-static benchmarks, tiny real-world n (10–20 trials, no CIs), "emergent" marketing (π₀.₇), and **no accepted action↔world consistency / world-fidelity-under-speed metric**.

**Most promising fix direction (recurring across the notes):** make the frozen/guided region **observation-conditional** — shrink it on *surprise* (predicted ≉ observed) to recover replanning, and gate action guidance on predicted-vs-observed consistency rather than trusting the rollout open-loop.

## Deep dive (2026-06-09): is a WAM new, or a VLA with a different backbone?
*(From `/go-deeper`. **Human** positions are the human's; the rest is AI analysis — not "Your take.")*

**Diagnostic question:** *is the world branch on the inference critical path, and is its output consumed (to condition / plan / verify actions) at runtime?*
- **Case A — world as training-time auxiliary** (deploy samples actions only, video branch dropped): at inference it *is* a VLA — same flow-matching action head, backbone merely co-trained on video. Benefit = dynamics-aware features + an action-free-video data lever; smoothness/speed = the same problem as a VLA (RTC applies unchanged).
- **Case B — world in the loop** (future generated + consumed at runtime; Flash-WAM's "video-then-action", X-WAM's joint async denoise): genuinely new — a *forward model at runtime* enables MPC-style rollout/scoring + verification a VLA structurally can't. All the inference pain lives here.

**Root cause (Human's point, generalized).** An *action* is a command you own → freezable (RTC). A *predicted state* is a contact-mediated consequence you don't: commanded = achieved only under **perfect tracking and no contact** (**Human**). Under contact it's irreducibly a belief — and the world branch is *most* useful exactly where it's *least* reliable (contact-rich), so utility and reliability are anti-correlated. A VLA sidesteps forward contact dynamics (obs→action); a WAM re-introduces them. (SAIL already buys back the *tracking* half via its commanded≠reached "reached-pose" target; contact is the open half.)

**Why Case B fights *smoother + faster*:**
- *Smoother:* action conditioning rides on a regenerating world; if the prediction jumps, the action jumps even with action-inpainting. Needs world *stability that still updates on new obs* → a predict–correct (filtering) problem, not inpainting. **Commit+inpaint the actions; predict+correct the world** — RTC only does the first.
- *Faster:* the world branch is on the action's critical path; async decoding breaks the dependency but desyncs (early action vs late-resolved world); and since the world's value *is* its fidelity (the slow part), every speedup hollows it → **Case B drifts back to Case A**, unmeasured.

**Direction worth trying:** asymmetric-commitment inference (freeze/inpaint actions; recursively *estimate* the world, never frozen); **contact-gated horizon** (shrink the open-loop region toward zero at contact, gated on predicted-vs-observed residual or force/tactile); **decouple representation from rollout** — keep the world objective mostly training-time, and at runtime use a *few-sample latent MPC* to *score* candidate action chunks rather than full pixel rollout.

**Open (yours) 🟡:** (a) generate the world vs merely *score* against it — would a cheap consistency *discriminator* beat a generative rollout for verification? (b) at what control rate / contact intensity does world-in-the-loop stop paying vs a faster reactive VLA + better force control? (c) what minimal test would convince you a *fast* WAM still has a live world model, and isn't Case A in disguise?
