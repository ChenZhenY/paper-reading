---
title: "ForceHarness: Turning Force into Action and Physics for Frozen Frontier Models"
short: ForceHarness
authors: [Ke Sun, Kevin Yuchen Ma, Yike Zhang, Yanzhe Chen, Mike Zheng Shou]
year: 2026
venue: preprint
summary: "A three-layer harness lets a frozen API model regulate contact with self-terminating admittance primitives and read force back as physical quantities with uncertainty."
url: https://showlab.github.io/ForceHarness/
pdf: https://arxiv.org/pdf/2611.21099
html: https://arxiv.org/html/2611.21099
code: https://github.com/showlab/ForceHarness
topics: [force-sensing, contact-rich-manipulation, compliance-control, robot-use-agents, robotic-manipulation]
status: skimmed
rating:
related:
  - 2026-impact-internal-model-predictive-control-forceful
  - 2022-learning-preconditions-hybrid-force-velocity-controllers
  - 2026-contact-grounded-policy-visuotactile
  - 2026-training-reasoning-models-simulation-real-robots
  - 2026-envisioning-agentic-robotics
  - 2026-cleo-robot-use-to-robot-dev
added: 2026-12-02
---

# ForceHarness: Turning Force into Action and Physics for Frozen Frontier Models

## Key insights
Contribution: how can an API-only frozen model use force it cannot see or close in time? ForceHarness answers by splitting the loop: stock impedance turns a clamped pose lead into force (admittance integrates the force error), each primitive stops on a contact event, and a fixed estimator returns mass, friction, stiffness, or advance with σ — never a task verdict. The non-obvious calibration move, on a sensorless FR3, is when to read: tare at rest, settle, report within-episode deltas, because joint-torque zeros drift with pose and no filter removes that bias.

## Implementation & results
Twelve primitives share one admittance loop on the stock impedance controller: target lead is clamped, force error integrates to a velocity, and the call ends on a contact event. Estimators are averages and least squares (mass |F_z|/g, friction |F_t|/F_n), with σ and flags, no learned head. Sensorless FR3: Astra 2/60→54/60, Sol 47/60. HiddenPhys 87/140→135/140, matching the expert 136/140 and beating demo-trained DP/π0.5/ForceVLA (65–83/140) with zero handle damage. ForceBench 70%→87.5%, but the no-force harness already scores 70% and tools were tuned on 8 of 10 eval seeds. Quantities lift smaller models' load decisions (0.57→0.85); frontier Sol is flat across feedback forms.

## How this relates to what I've read
**Contribution type: implementation** — hybrid force control plus a language return type, not a new controller. What the neighbours do not have is the termination contract and the (value, σ, flag) tool result.

- **Same wrench, opposite consumer vs [[2026-impact-internal-model-predictive-control-forceful]].** Both recover hand force from joint torques by a Jacobian least squares on a sensorless Franka. IMPACT injects that estimate as 1000 Hz feedforward torque under a kinematic policy. ForceHarness never commands torque: it leads the stock impedance target, stops on a contact event, and hands the model a quantity. The recorded sys0 note on IMPACT worried about noise and constant disturbances; this paper's answer is tare / settle / within-episode deltas, and it only claims quasi-static contact.
- **[[2022-learning-preconditions-hybrid-force-velocity-controllers]] without the learned gate.** HFVC synthesizes analytic hybrid force-velocity skills and learns when they succeed. ForceHarness ships a fixed menu (search, insert, screw, …) and lets the frozen model sequence them. No precondition model. The menu is the human knowledge a scaling argument would expect a later model to eat.
- **Unlearned dual of [[2026-contact-grounded-policy-visuotactile]].** CGP predicts tactile and inverts it to a compliance reference. ForceHarness does not predict contact; the primitive makes it, and the translation layer describes what happened. No demos, no map.
- **Robot-use, not robot-dev.** Against [[2026-training-reasoning-models-simulation-real-robots]] and [[2026-envisioning-agentic-robotics]], the model stays in the episode (seconds per call) while force closure sits in an S1/S0 primitive — why air-hockey reactivity is admitted as out of scope. [[2026-cleo-robot-use-to-robot-dev]] takes the other horn: distill and leave.

Deep links: sensing and tare [§3.2](https://arxiv.org/html/2611.21099#S3.SS2), admittance loop [§3.3](https://arxiv.org/html/2611.21099#S3.SS3), physics layer [§3.5](https://arxiv.org/html/2611.21099#S3.SS5), real FR3 [§5.1](https://arxiv.org/html/2611.21099#S5.SS1), ablation [§5.4](https://arxiv.org/html/2611.21099#S5.SS4), latency limit [§J.1](https://arxiv.org/html/2611.21099#SJ.SS1).

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] **Critical — what did 2/60→54/60 actually measure?** Four of six real tasks ship procedural hints, the no-force control is missing the contact tools (not just the readings), and ForceBench tools were tuned on 8 of 10 eval seeds with n=10. If you deleted the hints and froze the menu before seeing those seeds, which number do you expect to survive: the contact tasks, or only weigh/probe?
- [ ] **Critical — does the physics layer scale (Sutton)?** Frontier Sol is flat from raw numbers to quantities (0.87–0.91). Smaller models need the harness-computed quantities (decision accuracy 0.57→0.85). Is (value, σ, flag) a stable sensor API, or a temporary prosthesis until the model can read a trace?
- [ ] **Creative — which sys0, this or IMPACT?** Your note on [[2026-impact-internal-model-predictive-control-forceful]] wanted trajectory in, force out, at high rate. ForceHarness's inner loop is a self-terminating tool the model calls between multi-second pauses. For the contact you actually want, is the primitive a torque feedforward, or a tool that returns and stops?
- [ ] **Creative — what would you do next, given [[2026-cleo-robot-use-to-robot-dev]]?** Cléo writes and tosses by imitating a teacher and never reports force. Would you distill ForceHarness traces into that student, or is the explicit return the part you refuse to amortize away?
- [ ] **Goal-driven — noise.** IMPACT's open worry was high-frequency force noise. ForceHarness does not filter better; it refuses to read until the arm is still, and compares deltas inside the episode. Does that settle the worry, or does the settle-then-read rule disqualify it for anything dynamic?

## Q&A log
- **2026-12-02 — ingested via `/read-paper` (effort: med).** Source: arXiv HTML `https://arxiv.org/html/2611.21099` (id 2611.21099) plus the project page `https://showlab.github.io/ForceHarness/`. Code `https://github.com/showlab/ForceHarness` not inspected past the README blurb. Deep-link anchors follow arXiv HTML section ids and were not click-verified. Human flagged this, with Cléo, as the current focus. Pass 2 only; pass 3 (`/go-deeper`) outstanding.
