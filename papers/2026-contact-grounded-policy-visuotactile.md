---
title: "Contact-Grounded Policy: Dexterous Visuotactile Policy with Generative Contact Grounding"
short: CGP
authors: [Zhengtong Xu, Yeping Wang, Ben Abbatematteo, Jom Preechayasomboon, Sonny Chan, Nick Colonnese, Amirhossein H. Memar]
year: 2026
venue: RSS 2026
summary: "A visuotactile diffusion policy predicts coupled state+tactile trajectories, then inverts them via a learned map into compliance-controller references, so contact becomes controller-executable."
url: https://arxiv.org/abs/2603.05687
pdf: https://arxiv.org/pdf/2603.05687
html: https://arxiv.org/html/2603.05687v1
topics: [tactile-sensing, compliance-control, contact-rich-manipulation, robotic-manipulation, diffusion-models]
status: skimmed
rating:
related: [2026-impact-internal-model-predictive-control-forceful, 2026-forceband-learning-forceful-manipulation-semg, 2022-learning-preconditions-hybrid-force-velocity-controllers]
added: 2026-07-01
---

# Contact-Grounded Policy: Dexterous Visuotactile Policy with Generative Contact Grounding

## Key insights
Contribution: how should a policy output *contact*, not just kinematics? CGP's answer — under a fixed tactile sensor + compliance controller, contact is captured by the triplet **(state x, tactile u, controller reference a)**: interaction shows up as the **a-vs-x discrepancy**, its outcome in u. So a diffusion policy predicts the *coupled (x,u) trajectory*, and a learned **contact-consistency map a = ℳ_φ(x,u)** inverts predicted sensation into a controller-executable reference — a compact, setup-specific contact model learned from paired teleop data. The novel move: predict the sensory *consequence*, then **ground** it as something the controller can physically realize — no explicit contact locations or dynamics.

## Implementation & results
Diffusion policy π_θ predicts T=16 steps of coupled state+tactile from O_t, executes 8 (5 Hz, U-Net + DDIM-8). Tactile is VAE-compressed to a latent (sim 32-d for a 768-pt array; real 80-d over 4× Digit360), so one design spans vision-based and dense-array sensors. ℳ_φ is an MLP emitting a **residual** offset from current state → arm operational-space impedance + hand joint-space PD (Allegro/Tesollo). Sim success: jar-opening **93.3%** (vs 66.7/73.3 visuotactile/visuomotor DP), egg 74.8, wiping 58.4, flip 66; real flip **80 vs 60**. Money ablation: state+tactile→target MAE **5.94e-3 rad** vs 10.6 (state-only) / 12.2 (tactile-only), generalizing to 11 unseen objects.

## How this relates to what I've read
**Contribution type: new idea + implementation** — a *representation/interface* move (contact as a controller-realizable triplet + a learned inverse map), realized as a visuotactile diffusion policy.

- **Same diagnosis, opposite cure vs [[2026-impact-internal-model-predictive-control-forceful]].** Both open on the identical complaint — policies emit pure kinematics, so interaction force is only an *implicit* side-effect of the controller's tracking error. IMPACT's cure is **proprioceptive + online**: regress a feedforward *torque* from joint-torque residuals via a 1000 Hz internal model, using **no contact sensor**. CGP's is **exteroceptive + offline**: predict *tactile* consequences and invert them to a target-state reference through ℳ_φ, learned from paired teleop — and it **requires** a tactile sensor and one specific compliance controller. IMPACT holds the plan fixed and *adds* force; CGP folds contact into the reference the plan already outputs. Forward force model (IMPACT) vs inverse contact map (CGP).
- **Robot-side counterpart to [[2026-forceband-learning-forceful-manipulation-semg]] (the EMG link).** ForceBand *senses* force on the human to manufacture labels; CGP *grounds* tactile on the robot to produce control. One labels, one grounds — neither controls measured force directly. CGP is **not** an EMG paper; the tie is the shared "make contact first-class" agenda across the [[force-sensing]] / [[emg]] corner.
- **Learned mapping vs analytic-controller-with-learned-gate [[2022-learning-preconditions-hybrid-force-velocity-controllers]].** HFVC synthesizes the force controller analytically and *learns when it works* (a precondition); CGP learns the contact→reference *mapping itself* and leans on a generic compliance controller to realize it. Both accept model-free contact; opposite split of learned vs analytic.

Deep links: triplet + a-vs-x discrepancy [§III-B](https://arxiv.org/html/2603.05687v1#S3.SS2); contact-consistency map a=ℳ_φ(x,u) [§III-C](https://arxiv.org/html/2603.05687v1#S3.SS3); results [§V, Table II](https://arxiv.org/html/2603.05687v1#S5); sensor/controller-specific + single-task limitations [§VI](https://arxiv.org/html/2603.05687v1#S6).

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->

**Initial take (Zhenyang — from prompt, 2026-07-01)** 🟢 — *your words, recorded; edit/expand freely.*
- The core observation: under a fixed tactile sensor + compliance controller, contact is captured by the triplet **(actual state, tactile feedback, controller reference)**. The paper wires it as (x,u)→a; **playing which of the three are inputs vs outputs could yield a different — possibly more useful — model.**
- Followup idea: **scale the calibrated paired data → a foundation model that predicts the control command from predicted force + current state.**

**Open prompts** (🟡 — mine to provoke, yours to answer; mark 🟢 when done):
- [ ] **Your idea 1, sharpened (creative):** the triplet has one free choice of factorization. CGP picks the *inverse* map (x,u)→a — "make this predicted sensation executable." The other direction, (a,x)→u, is a *forward contact/tactile model* — predict what you'll feel from what you command. Which buys more? An inverse map only makes one predicted trajectory realizable; a forward model gives you a **contact world-model** to plan/CEM/MPPI against (cf. [[mppi]]). Do you want the executor, the predictor, or both stitched into a predict-then-ground loop?
- [ ] **Your idea 2, vs the paper's own §VI (critical + goal-driven):** the foundation-model dream collides head-on with CGP's stated limitation — ℳ_φ "does not readily transfer across sensor types or controller configurations." The mapping is precisely the *least* transferable piece: it encodes one controller's compliance and one sensor's calibration. So does your foundation model have to be **conditioned on controller params + sensor calibration** (the paper's proposed fix), and is that then "one model" or a *family*? And you said predicted *force* — CGP predicts raw *tactile*, not force. Does scaling demand a common **force** representation (bridging [[2026-forceband-learning-forceful-manipulation-semg]]'s measured force and [[2026-impact-internal-model-predictive-control-forceful]]'s estimated wrench) so the model isn't welded to one sensor's readings?
- [ ] **Is "grounding" doing the work, or is it tactile-as-aux-loss? (critical):** CGP only modestly beats the *visuotactile* DP that already ingests tactile (flip 66 vs 58, wiping 58.4 vs 43.6) — except jar-opening (93.3 vs 66.7). Is the win from the **mapping** ℳ_φ, or just from the auxiliary task of *predicting* tactile (representation learning)? What isolates it — "predict tactile but don't map" vs "map"?
- [ ] **Which layer is your foundation model at? (goal-driven, ties to your sys0 thread):** ℳ_φ is an *inverse* contact map running at **5 Hz**; IMPACT's internal model is a *forward* force predictor at **1 kHz**. Your earlier sys0 shape was "planned traj in → forceful command out, at high frequency." CGP's contribution sits at the *policy/representation* layer, not the reactive control layer. Does your foundation model live at CGP's layer, IMPACT's, or bridge them — and is 5 Hz fast enough for the contact loop you actually want?
- [ ] **Is calibrated paired data actually scalable? (Sutton / critical):** CGP's (x,u,a) triplets come from VR-teleop + mocap-glove demos under one fixed controller. "Scale the calibrated paired data" assumes that collection scales — but co-registering tactile with a reference under a fixed compliance setup may be the bottleneck, echoing [[2026-forceband-learning-forceful-manipulation-semg]]'s per-user calibration tax. Where does the data volume come from, and does the calibration requirement quietly cap it?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-07-01 — extraction (effort: med; user asked to focus on their two takeaways and to key it to force/tactile/EMG/compliance).** Sources: project page `https://contact-grounded-policy.github.io/` + arXiv HTML `https://arxiv.org/html/2603.05687v1` (RSS 2026; Xu (Purdue), Wang (UW–Madison), Abbatematteo/Preechayasomboon/Chan/Colonnese/Memar (Meta Reality Labs Research)). No code repo found on the project page (`code:` omitted). Numbers are from Table II (success) and Table III (hand-config-prediction MAE, ×10⁻³ rad). Real hardware: Allegro V5 (4-finger, 16-DoF) + 4× Digit360; sim: Tesollo DG-5F (5-finger, 20-DoF) + 768-pt dense array. Deep-link anchors (#S3.SS2, #S3.SS3, #S5, #S6) were **inferred** from IEEE→latexml section mapping (III-B→S3.SS2, III-C→S3.SS3, §V→S5, §VI→S6), not individually click-verified. **Topic call:** tagged `tactile-sensing`/`compliance-control` (both minted) + `contact-rich-manipulation`/`robotic-manipulation`/`diffusion-models`; deliberately did **not** tag `emg` (no EMG content) or `force-sensing` (defined here as force *measured for labels* — CGP grounds tactile for control) — the force/EMG cluster is reached via `related:` links instead. Initial take above is the user's own words from the prompt, recorded and marked 🟢. Pass 2 only; pass 1 (human skim) done, pass 3 (`/go-deeper`) outstanding.
