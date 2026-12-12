---
area: robotics
---

# Robotic Manipulation

Umbrella for robots physically manipulating objects. Too broad to navigate by alone — use the
sharper sub-topics below. Every current paper is also under
[task-and-motion-planning](task-and-motion-planning.md).

## Papers
- [Blind Assembly (2026)](../papers/2026-blind-proprioceptive-assembly.md) — last-mile peg/gear/nut from 0.6 s of joint history; no vision, F/T, or tactile; mjfit for exact-clearance MuJoCo assemblies.
- [TouchWAM (2026)](../papers/2026-touchwam-tactile-dexterous-world-action.md) — tactile dexterous world-action model: 67-region touch latent, 24 anatomical hand slots, and a reflex on predicted-vs-measured touch.
- [EigenDEXplore (2026)](../papers/2026-eigendexplore-structured-exploration-dexterous-manipulation.md) — human-hand PCA structures exploration noise without restricting the policy's joint-space actions; evaluated across six hands.
- [Morphometric Imitation (2026)](../papers/2026-morphometric-imitation-hand-retargeting-sim-to-real.md) *(queued)* — dexterous manipulation from one human demo via morphology/contact-aware retargeting + residual RL + distillation.
- [Calinon-VarStiff (2010)](../papers/2010-learning-based-control-safe-hri-redundancies.md) — variable stiffness from demonstration variance: soft where demos scatter, stiff where they agree; slack spent on human-safe compliance.
- [Deep Affordance Foresight (2020)](../papers/2020-deep-affordance-foresight-planning-through.md) — multi-step manipulation via affordance foresight.
- [Search-Based Task Planning + Skill Effect Models (2022)](../papers/2022-search-based-task-planning-learned-skill-effect.md) — long-horizon manipulation by searching learned skills.
- [Learning Preconditions of HFVCs (2022)](../papers/2022-learning-preconditions-hybrid-force-velocity-controllers.md) — contact-rich, non-prehensile manipulation.
- [Deep Visual Reasoning (2020)](../papers/2020-deep-visual-reasoning-action-sequences-tamp.md) — sequential manipulation skeletons from an image.
- [ForceBand (2026)](../papers/2026-forceband-learning-forceful-manipulation-semg.md) — wrist sEMG band that labels per-finger contact force in human demos, for forceful (squeeze) manipulation.
- [IMPACT (2026)](../papers/2026-impact-internal-model-predictive-control-forceful.md) — forceful manipulation by decoupling a kinematic imitation policy from a 1000 Hz internal-model feedforward force loop.
- [Contact-Grounded Policy (2026)](../papers/2026-contact-grounded-policy-visuotactile.md) — dexterous visuotactile diffusion policy that grounds predicted contact in a compliance controller.
- [Behavior Prompting Policy (2026)](../papers/2026-behavior-prompting-policy-demonstrations-as-prompts.md) — conditions a diffusion policy on a single demonstration (as pooled in-context tokens) to specify unseen tasks at test time.
- [NovaFlow (2025)](../papers/2025-novaflow-zero-shot-manipulation-actionable-flow.md) — zero-shot, demo-free manipulation by distilling 3D object flow from a generated video and executing it analytically (Kabsch/MPC).
- [Zero-WAM (2026)](../papers/2026-zero-wam-in-context-world-action-modeling.md) — zero-shot cross-task manipulation by prompting a world-action model with an in-context human video.
- [mimic-video (2025)](../papers/2025-mimic-video-video-action-models.md) — dexterous bimanual manipulation from a frozen video DiT's features; 10× less action data than a matched VLA.
- [DiT4DiT (2026)](../papers/2026-dit4dit-jointly-modeling-video-actions.md) — generalizable manipulation (Unitree G1) from a jointly-trained video-DiT + action-DiT cascade on ~15% of GR00T's data.
- [Live Imitation (2026)](../papers/2026-live-imitation-robot-learning-minutes.md) — from power-on, train a diffusion policy on human interventions and deploy weights a median of 115 ms old; wall-clock, not samples, is the score.
- [ForceHarness (2026)](../papers/2026-forceharness-turning-force-into-action.md) — frozen model, self-terminating force primitives, physical quantities with uncertainty returned as the tool result.
- [Cléo (2026)](../papers/2026-cleo-robot-use-to-robot-dev.md) — robot-dev agent: real2sim, privileged demos, distilled real-time student, agent out of the loop.
- [FlashRobo (2026)](../papers/2026-flashrobo-realtime-reasoning-policy.md) — PEAR-27B plus a success-gated length reward and a two-GPU decode kernel; median LIBERO decisions at 1.37 Hz, still one pose each.
- [PEAR (2026)](../papers/2026-training-reasoning-models-simulation-real-robots.md) — a reasoning LM uses cameras/state as context and writes robot actions as text, learned by simulation-only Robot-Use RL.
- [Agentic Robotics (2026)](../papers/2026-envisioning-agentic-robotics.md) — roadmap for evaluating agentic robot systems: intent, skills/tools, body control, verification, deadlines, and delegable responsibility.

## Sharper sub-topics
[learned-skill-models](learned-skill-models.md) · [learned-preconditions](learned-preconditions.md) ·
[contact-rich-manipulation](contact-rich-manipulation.md) · [force-sensing](force-sensing.md) · [tactile-sensing](tactile-sensing.md) · [compliance-control](compliance-control.md) · [feedforward-control](feedforward-control.md) ·
[in-context-learning](in-context-learning.md) · [object-flow](object-flow.md) ·
[structured-exploration](structured-exploration.md) ·
[affordances](affordances.md) · [visual-reasoning](visual-reasoning.md) · [lifelong-learning](lifelong-learning.md) ·
[robot-use-agents](robot-use-agents.md) · [robot-dev-agents](robot-dev-agents.md) · [agentic-robotics](agentic-robotics.md) · [time-efficiency](time-efficiency.md)
