---
title: "ForceBand: Learning Forceful Manipulation with sEMG"
short: "ForceBand"
authors: [Botao He, Zhi Wang, Linna Kuang, Ishaan Ghosh, Jitendra Malik, Yiannis Aloimonos]
year: 2026
venue: preprint
summary: "A ~$300 wrist sEMG+IMU band and spectrogram-transformer that recover per-finger contact forces from human demos, force-enriching video data vision alone can't label."
url: https://arxiv.org/abs/2606.26093
pdf: https://arxiv.org/pdf/2606.26093
html: https://arxiv.org/html/2606.26093v1
code: https://github.com/Bottle101/ForceBand
topics: [emg, force-sensing, human-video, robotic-manipulation]
status: skimmed
rating:
related: [2026-do-as-i-do-dexterous-manipulation-data, 2022-learning-preconditions-hybrid-force-velocity-controllers]
added: 2026-06-26
---

# ForceBand: Learning Forceful Manipulation with sEMG

## Key insights
**Contribution:** can a cheap wearable recover the *contact forces* in human manipulation demos that monocular video can't see? ForceBand says yes — from muscle activity, not pixels. Non-obvious moves: (1) **anatomically-guided, non-uniform** electrode placement (7 over finger-flexor muscles, 1 over wrist flexor) beats even spacing — layout, not channel count, drives accuracy ([S2.SS1](https://arxiv.org/html/2606.26093v1#S2.SS1)); (2) **transparent gel finger-cots** embed the fingertip-force ground truth without occluding the hand, keeping force labels co-registered with egocentric video ([S2.SS2](https://arxiv.org/html/2606.26093v1#S2.SS2)); (3) the empirical wedge against pure-vision pipelines like [[2026-do-as-i-do-dexterous-manipulation-data]] — force is recoverable from EMG+IMU but, the paper argues, not from pixels, which see only kinematics.

## Implementation & results
**Hardware:** 8-ch bipolar sEMG on an ADS1299 front-end (0.14 µV_rms, SNR 119.5) + 10-DoF IMU, 250 Hz, 3D-printed, ~$300 with open BOM. **Model (EMG2Force):** 5 s windows → STFT spectrogram (DINOv3 encoder) + raw-time 1D-CNN → transformer decoder → 5 per-finger forces. **Calibration:** ~15 min per-user random play with FSR finger-cots active; 10 h video+sEMG+IMU+force dataset, 4 users. **Accuracy:** sub-Newton MAE on a 0–20 N range (~0.8 N anatomical vs 0.94 N even, [Table 1](https://arxiv.org/html/2606.26093v1#S5.SS1)); >50% lower force error than vision baselines FEEL/VISOR-HOS ([Fig 4](https://arxiv.org/html/2606.26093v1#S5.F4)); contact PR-AUC 0.76 vs 0.40. Downstream: 87% robot pick-squeeze-place vs ~0–20% squeeze for grippers.

## How this relates to what I've read
**Contribution type:** an *instrument + dataset* (systems/implementation), not a new algorithm — EMG2Force is a fairly standard spectrogram-transformer; the novelty is the sensing apparatus and the force-labeled corpus it produces.

**Complements-and-rebuts [[2026-do-as-i-do-dexterous-manipulation-data]]:** same goal — turn human demos into robot manipulation data — but the opposite stance on *force*. Do-as-I-Do reconstructs contact-free kinematics from monocular video and *invents* the forces in sim during MPPI retargeting; ForceBand's thesis is that the force label must be **measured** (EMG), because vision can't recover it — its >50%-better-than-FEEL result *is* that claim. The take-prompt I flagged on that note ("commanded ≠ achieved once contact enters; is sim-inferred contact a usable label?") is exactly the gap ForceBand attacks from the hardware side.

**Same thread, other side of the robot as [[2022-learning-preconditions-hybrid-force-velocity-controllers]]:** that note *controls* force on the robot (HFVCs absorbing contact uncertainty); this *senses* force on the human to manufacture training targets. Force-sensing hardware and the [[emg]] / [[force-sensing]] slugs are new to the DB — a fresh wearable-sensing corner adjacent to [[contact-rich-manipulation]] and [[human-video]].

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Critical — is the vision comparison a fair ceiling or a strawman?** FEEL is DINOv3 + MLP on *frozen* features and VISOR-HOS is a hand-state detector; neither is built to regress force. Does ">50% lower error than vision" license the strong claim "vision *can't* see force," or only "these baselines don't"? Would a vision model given mass/deformation/temporal-contact cues close much of the gap — and if so, is the EMG advantage about *force* or about *better-supervised features*?
- [ ] **Critical / scaling (Sutton) — does per-user calibration kill the data-engine pitch?** 15-min per-user calibration, 4 users, sEMG's notorious session/electrode-shift drift. Is zero-/few-shot cross-user transfer (the thing that makes this a *scalable* labeler) demonstrated, or asserted from "large sEMG datasets generalize"? Does the recalibration tax echo Do-as-I-Do's ~4% clip yield — i.e. quietly erase the "scale by watching humans" win?
- [ ] **Critical — is fingertip-normal-force the right label?** FSRs in gel cots give scalar normal force at one patch — no shear, torque, or full contact wrench, and FSRs themselves drift/hysterese. For *forceful* manipulation, does normal force capture what decides slip/grip success, or is the ground truth you regress already the wrong target?
- [ ] **Creative — what would you do next? A bootstrap, not a permanent wearable.** The gel-cot trick co-registers measured force with un-occluded video. Does that set up a **vision→force distillation** — train ForceBand once, then learn to predict its force from video alone — so you drop the band at scale and recover force *from pixels after all*? Is ForceBand best read as a teacher for a vision force-estimator?
- [ ] **Goal-driven — plugging force into your contact-rich/TAMP agenda.** A per-finger force *trajectory* is now a free label on human demos. What's the minimal interface that turns it into something usable — a target for [[2022-learning-preconditions-hybrid-force-velocity-controllers]]-style force controllers, a precondition/affordance signal, or a reward — and at which layer (skill, planner, policy) does measured human force actually buy you robot capability?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
2026-06-26 — Ingested via `/read-paper` (effort med; user asked to focus on hardware design, data/calibration workflow, accuracy). Sources: arXiv HTML https://arxiv.org/html/2606.26093v1 (title/authors/venue: He, Wang, Kuang, Ghosh, Malik, Fermüller, Wu, Mao, Liu, Qi, Aloimonos; Amazon FAR / UMD / JHU; preprint) + project page https://forceband-emg.github.io/. Code/BOM: https://github.com/Bottle101/ForceBand; dataset "coming soon"; video https://www.youtube.com/watch?v=Otw6uXZV3kY.
- **Hardware:** 8-ch bipolar sEMG, ADS1299 front-end (0.14 µV_rms, SNR 119.5), 250 Hz, OpenBCI Cyton DAQ; 10-DoF IMU (3 accel / 3 gyro / 4 orientation); daisy-chains to 16 ch (App. B). Ground truth = thin-film FSRs inside transparent gel finger-cots. ~$300, 3D-printed, open BOM.
- **Workflow:** ~15-min per-user calibration (random play with cots active) + short placement-validation gestures; 10 h synchronized egocentric video + sEMG + IMU + per-finger force; actions pinch/grasp 46% / pick-place 27% / open-close 16% / pour 11%; EMG2Force = STFT spectrogram (DINOv3) + 1D-CNN time branch → transformer decoder, 5 s / 1250-sample windows → 5 per-finger forces.
- **Accuracy:** sub-Newton MAE; anatomical placement < even spacing (Table 1 — sources disagree on the exact value, ~0.77 vs ~0.85 N; even ≈0.94 N — confirm against the live table); >50% lower force error than FEEL/VISOR-HOS vision baselines (Fig 4); contact PR-AUC ring 0.76 vs 0.40, pinky 0.59 vs 0.31; ablation MAE 0.92 (full) → 1.14 (no spectrogram) / 1.02 (no IMU); force range ~0–20 N; 87% robot pick-squeeze-place on 9 objects vs ~0–20% squeeze for gripper baselines (Table 2). Latency not reported (5 s window).
- **Caveat:** HTML deep-link anchors (#S2.SS1, #S2.SS2, #S5.SS1, #S5.F4) inferred from the fetch's section labels, not individually verified against the rendered page. No high-effort related-work search run.
