---
title: "Robot learning: From the decade of action to the decade of interaction"
short: "Decade of Interaction"
authors: [Danfei Xu, Yuke Zhu, Shuran Song, Georgia Chalvatzaki, Ken Goldberg, Nima Fazeli]
year: 2026
venue: "Science Robotics"
summary: "A command is still control: interaction starts when a failure is explained, the fix sticks on the next try, and another robot can take it."
url: https://www.science.org/doi/10.1126/scirobotics.aej9312
pdf: https://www.science.org/doi/pdf/10.1126/scirobotics.aej9312
html: https://www.science.org/doi/full/10.1126/scirobotics.aej9312
topics: [review]
status: skimmed
rating:
related:
  - 2026-envisioning-agentic-robotics
  - 2026-pi-0-7-steerable-generalist-robot-model
  - 2026-live-imitation-robot-learning-minutes
  - 2026-forceharness-turning-force-into-action
  - 2026-zero-wam-in-context-world-action-modeling
  - 2026-cleo-robot-use-to-robot-dev
added: 2026-12-12
---

# Robot learning: From the decade of action to the decade of interaction

## Key insights
Contribution: once a policy can act, how does anyone inspect, correct, or reuse what it learned without another training run? Interaction, narrowly: a command is still control. It starts when a failed fold is explained, a corner-grip sticks on the next towel, and another robot can take the fix. Four forms — steer mid-task, probe perception and confidence, refine from a few in-context demos, transfer a packaged skill to a new body. Under that cut, the Gibsonian decade stored competence in weights, and sim-to-real is Helmholtzian only while training.

## Implementation & results
No experiment. The apparatus is a taxonomy. Three clocks: robot time (real RL), human time (teleop imitation, where manipulation scaled), simulation time (locomotion; narrow objective, transparent quasi-direct-drive). Ladder: fixed automation, then variational automation — one task under wide variation, scored by uptime, cycle time, throughput, cost, and self-recovery — then dexterity, where vision cannot see force, slip, or compliance. Proposed, unmeasured metrics: corrections until a fix sticks, whether stated confidence predicts success, and how much of a skill survives a new body.

## How this relates to what I've read
**Contribution type: unification** — an agenda, not a method. Same genre as [[2026-envisioning-agentic-robotics]], different cut: that roadmap splits S2/S1/S0 and scores a live deadline; this essay stays on the perception-action loop and says the missing loop is inter-agent. Fig. 1 is the picture: each robot has its own data flywheel, and between agents only actions are visible.

- **Gibsonian policies already in the DB still fail their bar.** [[2026-pi-0-7-steerable-generalist-robot-model]] steers by context, but the context is baked in at training, which they still call batch. [[2026-live-imitation-robot-learning-minutes]] makes the retraining cycle minutes and keeps it off the query path; their refining bar is stricter — a few demos take effect with no fine-tune (they point at keypoint action tokens). [[2026-cleo-robot-use-to-robot-dev]] is the exchange that leaves: rebuild in sim, distill a ~45 ms student, exit the loop. Their definition wants the fix to land during operation and to be passable to another body.
- **Closest existing probe.** [[2026-forceharness-turning-force-into-action]] lets a frozen model read force as quantities with uncertainty and steer contact with admittance primitives, no weight update. That is their "shared substrate" in miniature, and it is force — which their dexterity section says computed-torque stacks still treat as a tradeoff. Six tactile families (piezoresistive, capacitive, Hall, pressure, vision-based, audio), each with pathologies, and simulators that still miss friction and soft bodies. [[2026-robotac-scalable-tactile-sensor-simulation]], [[2025-taccel-gpu-tactile-simulation]], and [[2026-tactx-shared-tactile-representations]] are unread answers to that sentence: render the gel, or align the sensors, rather than name the gap.
- **World models are demoted.** [[2026-zero-wam-in-context-world-action-modeling]] uses a predicted future as the interface a human video can steer. They grant that Helmholtzian return, then say video priors lack action, force, and touch and have the wrong body, and that a bigger world model is not the organizing principle. You can exchange only what you have organized.

Deep links (PDF, 7 pages): four forms [p. 1](https://www.science.org/doi/pdf/10.1126/scirobotics.aej9312#page=1); Fig. 1, the inter-agent loop [p. 2](https://www.science.org/doi/pdf/10.1126/scirobotics.aej9312#page=2); simulator as a Helmholtzian model distilled into a Gibsonian policy [p. 3](https://www.science.org/doi/pdf/10.1126/scirobotics.aej9312#page=3); variational automation and the six tactile families [p. 4](https://www.science.org/doi/pdf/10.1126/scirobotics.aej9312#page=4); towel test, shared substrate, and the three unmeasured metrics [p. 5](https://www.science.org/doi/pdf/10.1126/scirobotics.aej9312#page=5).

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->

- [ ] Critical: their refining bar is "a few demos, no fine-tune." [[2026-live-imitation-robot-learning-minutes]] bets the opposite — make the fine-tune so cheap and off the query path that "another training run" stops being the objection. Which bar is the real one, and what single comparison would separate them?
- [ ] Critical: sim-to-real is Helmholtzian at train time and Gibsonian at deploy, so both lenses describe the same system. Does the dichotomy still do work, or does every modern policy fit both sides?
- [ ] Critical (Sutton): the organizing principle is explicitly "beyond scaling bigger policies or bigger world models." What evidence would show that steer / probe / refine / transfer is not just the next thing scale absorbs — [[2026-pi-0-7-steerable-generalist-robot-model]] already looks like steering?
- [ ] Creative: Fig. 1's open arrow is a fix that robot A can hand to robot B. What is the smallest object you would actually pass — a corner-grip, a force quantity from [[2026-forceharness-turning-force-into-action]], a gel latent from [[2026-tactx-shared-tactile-representations]] — and which note is the substrate?
- [ ] Goal-driven: they say variational automation still has to be won on uptime and cycle time before dexterity. Your recent pile is force, tactile simulation, and minute-scale imitation. Does that pile sit on the dexterity rung while the field still owes a proof on the variational one — and where does the next experiment go?

## Q&A log
- **2026-12-12 — `/read-paper`, effort med.** Free full text at the DOI, plus the PDF text for page numbers (7 pages; "N of 7" footers). No code, no experiment. Viewpoint, 9 Dec 2026, *Sci. Robot.* **11**, eaej9312. Minted `review` as a methodology tag beside `study`: viewpoint / agenda essays. Did not mint `imagination` — Zhenyang wrote "review"/"imagation"; this essay's word is interaction, and "imagination" in the DB already means latent video rollouts (Dreamer is cited once, ref. 30). `related:` = Agentic Robotics (other agenda), π₀.₇ (action-decade generalist), Live Imitation (fine-tune they reject), ForceHarness (probe without a weight update), Zero-WAM (world model as interface), Cléo (exchange that leaves the loop).
