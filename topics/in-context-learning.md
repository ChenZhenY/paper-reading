---
area: robotics
---

# in-context-learning

Specifying a task at **test time by example** — feeding the model a prompt (here, a demonstration)
and having it adapt in the forward pass, with **no weight updates**. Imported from LLMs (few-shot
prompting); this DB tracks its use as a *policy-conditioning* mechanism for manipulation. Distinct
from gradient-based test-time *training* (TTT) and from [test-time-scaling](test-time-scaling.md)
(spending inference compute on search).

## Papers
- [Behavior Prompting Policy (2026)](../papers/2026-behavior-prompting-policy-demonstrations-as-prompts.md)
  — **BPP**: a single demonstration is the prompt; downsample obs/proprio, keep actions full-res,
  attention-pool each chunk into one token, condition a diffusion policy on it. Finds *task diversity*
  (not demos-per-task) drives the capability. Beaten baseline ICRT (in-context robot transformer) is
  the closest prior work, not yet in the DB.
- [Zero-WAM (2026)](../papers/2026-zero-wam-in-context-world-action-modeling.md)
  — the prompt is a cross-embodiment **human video** consumed by a WAM: prompt semantics flow through
  the predicted robot video (action head never attends the prompt), with an anti-shortcut IFP objective
  so the model can't ignore it. ICL pairs are auto-generated *from* robot trajectories (HumanGen).
  Confirms BPP's task-diversity finding at 8.6K tasks.

## Related
Sits next to the *steerability* line in [[2026-pi-0-7-steerable-generalist-robot-model]] (condition on
language + subgoal images instead of a full demo) — see [robotic-manipulation](robotic-manipulation.md)
and [diffusion-models](diffusion-models.md).
