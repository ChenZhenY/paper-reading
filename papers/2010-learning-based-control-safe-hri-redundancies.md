---
title: "Learning-based control strategy for safe human-robot interaction exploiting task and robot redundancies"
short: "Calinon-VarStiff"
authors: [Sylvain Calinon, Irene Sardellitti, Darwin G. Caldwell]
year: 2010
venue: IROS 2010
summary: "Turns demonstration scatter into a per-phase, per-direction stiffness schedule: stiffness ∝ inverse residual covariance of attractor fits, so slack phases become compliant for safety."
url: https://ieeexplore.ieee.org/document/5648931
pdf: https://calinon.ch/papers/Calinon-IROS2010.pdf
topics: [variable-impedance, compliance-control, robotic-manipulation]
status: read
rating:
related: [2026-contact-grounded-policy-visuotactile, 2026-impact-internal-model-predictive-control-forceful, 2026-forceband-learning-forceful-manipulation-semg, 2022-learning-preconditions-hybrid-force-velocity-controllers]
added: 2026-09-27
---

# Learning-based control strategy for safe human-robot interaction exploiting task and robot redundancies

## Key insights
Contribution: where in a taught task can the robot afford to be soft? Answer: wherever the demos disagree. A DMP-like mixture of time-activated PD attractors gets a **full 3×3 stiffness matrix per primitive**, set ∝ inverse covariance of the demos' residuals around each fitted attractor — low scatter → stiff, high scatter → compliant, per direction. Not physical stiffness: a **tolerance map** (which phases/directions tolerate tracking error), handed to an impedance controller as gains. The freed slack buys safety — a gaze/distance risk indicator drives a repulsive force and slows the phase clock — and lets a human push the arm mid-task.

## Implementation & results
Barrett WAM, torque control via inverse dynamics on a virtual mass; ~7 kinesthetic demos, end-effector pos/vel/acc only (orientation recorded, not learned). Attractor centers by least squares with a *nominal* gain ([Eq. 3](https://calinon.ch/papers/Calinon-IROS2010.pdf#page=2)); residual covariance → eigendecomposition, eigenvalues linearly rescaled into user-set [κ_min, κ_max] ([Eq. 4](https://calinon.ch/papers/Calinon-IROS2010.pdf#page=3)); damping fixed. Risk r = N(d)·N(ω) over head distance/gaze angle sets f_O = r·f_max and decay α = (1−r)α_max ([§II-B](https://calinon.ch/papers/Calinon-IROS2010.pdf#page=3)). Qualitative only: tray task stiffens at placement; ironing is stiff vertically, floppy in-plane; a lateral virtual force deforms the path more than a vertical one ([Fig. 5](https://calinon.ch/papers/Calinon-IROS2010.pdf#page=5)). No success rates, no baselines.

## How this relates to what I've read
**Contribution type: new idea** (variance → impedance schedule), lightly implemented. The oldest note in the [[compliance-control]] corner, and the ancestor of the "what should a policy output besides kinematics?" thread.

- **Third answer alongside [[2026-contact-grounded-policy-visuotactile]] and [[2026-impact-internal-model-predictive-control-forceful]].** CGP outputs a *reference* that a fixed compliance controller realizes; IMPACT adds a *feedforward force*; Calinon outputs the *gains themselves*, from demo statistics alone with no contact sensor and no dynamics model. Weakest sensing, weakest guarantees — but the only one of the three that produces an explicit, inspectable tolerance schedule.
- **Predates and partially answers the "orientation/precision" question in [[2022-learning-preconditions-hybrid-force-velocity-controllers]].** HFVC picks force-vs-velocity axes analytically from contact geometry; here the axis split falls out of data (ironing: stiff normal to table, soft in-plane) — but *cannot* tell contact-imposed low variance from intentionally precise motion, which HFVC's geometric reasoning gets for free.
- **Bears on [[2026-forceband-learning-forceful-manipulation-semg]] / human-data pipelines:** the estimator needs only state trajectories, so it transfers to human/UMI demos as a prior — but as a *tolerance* prior, not the measured force ForceBand supplies.

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->

**Your reading note (Zhenyang, 2026-09-27)** 🟢 — *your words, recorded; edit freely.*
- **Interpretation.** "Stiffness" here is a tolerance map: which phases and directions can tolerate tracking error. Mapping tolerance to a PD gain is just how you hand it to an impedance controller. Robot dynamics never enter the estimate; they're handled separately by inverse dynamics on a virtual mass.
- **Why phase/direction-dependent stiffness helps.** Precision only where the task demands it; elsewhere the slack buys compliance to humans, obstacle detours (risk indicator modulates a repulsive force and slows the phase), and disturbance robustness.
- **Payload.** Unmodeled payload changes inertia and gravity load, so same gain + same command gives different motion. Paper ignores this (light tray/iron). Needs payload ID or an outer loop.
- **Demo variance ≠ task tolerance.** 7 demos, teacher consistency, sensor noise, multimodality all corrupt it. Environment-constrained low variance (surface contact) is indistinguishable from intentional precision.
- **Heuristics.** Eigenvalue rescaling is ad hoc; fixed damping with variable stiffness; attractors fit with a nominal gain then gain swapped; orientation not learned.
- **Transfer to human/UMI data.** Inputs match (state only), so the tolerance idea carries over as an impedance schedule or per-dimension loss weight. But it needs demo alignment, is noisier, requires an impedance-capable robot, and is a prior, not a substitute for force sensing.

**Open prompts** (🟡 — mine to provoke, yours to answer; mark 🟢 when done):
- [ ] **Your contact-vs-precision confound, pushed (critical → creative):** a surface *does* make the vertical axis low-variance in the ironing demos, and the paper reads that as "track precisely" — which is the *wrong* action for contact (you want force regulation, not a stiff position gain into a table). Could a second signal disambiguate — e.g. the sign of the residual (one-sided scatter = constraint, symmetric = intent), or the velocity/acceleration residuals the paper computes but only uses for the fit? Or does resolving it inherently need what [[2026-contact-grounded-policy-visuotactile]] adds, a contact channel?
- [ ] **Per-dimension loss weight — is that the same object? (creative, your UMI idea):** an inverse-covariance *loss weight* trains the policy to be precise where demos agree; an inverse-covariance *impedance gain* makes the robot soft where they disagree. One shapes the mean, the other the closed-loop response. When do they diverge — and does a BC policy trained with chunked actions (cf. [[2026-why-action-chunking-improves-behavioral-cloning]]) already implicitly encode the first while the second stays unexploited?
- [ ] **Does it scale, or is 7 demos a feature? (Sutton):** with 7 demos the covariance is a rough, honest tolerance ellipsoid. With 10k UMI demos of a task, variance would encode *the population's* motion diversity, not any teacher's tolerance — the schedule may become uniformly soft. Is variance-as-tolerance an idea that only works in the small-data regime, and what replaces it at scale (per-episode residuals? conditioning on outcome)?
- [ ] **Dynamics-free by design — bug or feature for your sys0 thread? (goal-driven):** you noted dynamics never enter the estimate and payload breaks it. [[2026-impact-internal-model-predictive-control-forceful]] fixes exactly the payload half with a 1 kHz internal model. Is the natural stack "Calinon tolerance schedule sets K, IMPACT's internal model supplies feedforward for payload/contact," and if so, which layer decides when to *stop* being compliant on contact?
- [ ] **What did the paper actually show? (critical):** no baselines, no success metrics, tasks chosen so variance and tolerance coincide. Does the idea survive a task where demos are consistent for *incidental* reasons (teacher habit) in a phase where compliance would be safest?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-09-27 — ingestion from the human's own reading note (status: read).** Human supplied a complete pass-1+2 reading note; AI's job was to fit it to the schema, verify against the paper, situate it in the DB, and add non-duplicating prompts. Source: IEEE `ieeexplore.ieee.org/document/5648931` (stamp link not fetchable) → read the author's PDF at `calinon.ch/papers/Calinon-IROS2010.pdf`. Verified from the paper: 7 demos, 6/8 primitives (tray/ironing), OptiTrack head tracking at 30 fps, Eqs. 1–4, risk indicator. Paper cites source at `programming-by-demonstration.org/SylvainCalinon/` (likely stale; `code:` omitted). Deep links are PDF page anchors. **Topic call:** minted `variable-impedance` (learning a stiffness/impedance *schedule*, as distinct from `compliance-control` = the controller substrate) and tagged both; `robotic-manipulation` as the umbrella. Human's "Open questions / concerns" recorded verbatim-ish under Your take and marked 🟢; the AI prompts below them are new angles, not restatements.
