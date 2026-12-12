---
title: "Zero-WAM: In-Context World-Action Modeling from Human Videos for Open-Ended Task Generalization"
short: "Zero-WAM"
authors: [Jiaming Zhou, Qihang Zhang, Gangwei Xu, Cunxin Fan, Junwei Liang, Yinghao Xu]
year: 2026
venue: preprint
summary: "Specifies unseen manipulation tasks via in-context human-video prompts: 74K auto-generated human-robot ICL pairs plus a future-chunk objective that blocks history shortcuts."
url: https://arxiv.org/abs/2608.26103
pdf: https://arxiv.org/pdf/2608.26103
html: https://arxiv.org/html/2608.26103v2
code: https://robbyant-research.github.io/Zero-WAM/
topics: [robotic-manipulation, diffusion-models, in-context-learning, human-video]
status: skimmed
rating:
related: [2026-flash-wam-distillation-world-action-models, 2026-unified-4d-world-action-modeling, 2026-behavior-prompting-policy-demonstrations-as-prompts, 2026-do-as-i-do-dexterous-manipulation-data, 2025-novaflow-zero-shot-manipulation-actionable-flow]
added: 2026-08-29
---

# Zero-WAM: In-Context World-Action Modeling from Human Videos for Open-Ended Task Generalization

## Key insights
Can a WAM execute an *unseen* task specified only by an in-context *human* video — across the embodiment gap, no finetuning, no robot demo? Two moves. Data: it **inverts** the human→robot direction, synthesizing human videos *from* action-labeled robot trajectories (VLM task parse → image-edit first frame → video-gen → VLM filter), so paired ICL data scales by task sampling, not human collection — 74.2K pairs / 8.6K tasks ([§2.2](https://arxiv.org/html/2608.26103v2#S2.SS2)). Training: next-chunk prediction is shortcut-solvable from robot history, so the prompt gets ignored; IFP adds throwaway heads predicting strided future chunks from the backbone's features alone, forcing the prompt's task evolution into the backbone ([§3.3](https://arxiv.org/html/2608.26103v2#S3.SS3)).

## Implementation & results
LingBot-VA stack (Wan-2.2-TI2V-5B → causal MoT). The action head never attends the human prompt — task semantics arrive only through the predicted robot-video chunk, keeping action decoding pure inverse dynamics; the prompt sits as prefix memory behind a height-axis RoPE offset ([§3.2](https://arxiv.org/html/2608.26103v2#S3.SS2)). IFP: K=4 strided chunks, modules deleted at inference. Seven unseen RoboTwin 2.0 tasks: **46.95%** vs LingBot-VA 17.45% ([Table 2](https://arxiv.org/html/2608.26103v2#S4.T2)); real world 53.3/33.3/16.7% vs 43.3/10.0/0.0 ([Table 3](https://arxiv.org/html/2608.26103v2#S4.T3)). Attribution: text-only variant with task-balanced pretraining already hits 39.44%; w/o IFP 28.55%; ICL w/o pretraining 36.36% ([§4.4](https://arxiv.org/html/2608.26103v2#S4.SS4)).

## How this relates to what I've read
Third WAM note, but on a new axis: [[2026-flash-wam-distillation-world-action-models]] and [[2026-unified-4d-world-action-modeling]] attack *latency* (distillation / async denoising) and keep language as the interface; Zero-WAM attacks *task generalization* by changing the interface itself — the world branch earns its keep as the carrier of prompt semantics, not just a conditioning cost. Same-method sibling of [[2026-behavior-prompting-policy-demonstrations-as-prompts]] (ICL-for-manipulation), but the prompt is a cross-embodiment human video rather than a robot demo — cheaper to acquire for a task the robot has never done. Inverts [[2026-do-as-i-do-dexterous-manipulation-data]]: that pipeline converts human video into robot *training* data offline; Zero-WAM converts robot data into human video for training, then consumes human video at *test time*. Contrast [[2025-novaflow-zero-shot-manipulation-actionable-flow]]: both use video as task carrier, but NovaFlow distills a generated video into an open-loop plan; Zero-WAM conditions a closed-loop policy on it.

## 🟡 Your take (open)
- [ ] Critical (attribution): the headline +29.5 pts over LingBot-VA bundles three deltas — task-balanced data (+22.0 alone, text-only variant 39.44%), ICL (+7.5), IFP. Is "human video ICL" the contribution, or is this mostly a data-curation paper wearing an ICL frame? Would you have accepted the claim if Table 2's baseline had task-balanced pretraining too?
- [ ] Critical (assumption): training prompts are *generated* human videos — synthetic re-renders of the robot's own task distribution (Wan 2.7 / Kling / Nano Banana edits). Does generalization inherit the ceiling of what today's video generators can render, and would messy in-the-wild human video (real intent ambiguity, camera motion) survive at test time? Note [EgoWAM](https://arxiv.org/abs/2607.08436) bets the opposite: real egocentric human data, non-pixel world targets.
- [ ] Creative: IFP is a generic anti-shortcut lever — auxiliary strided-future heads that can only see the conditioning through the backbone. Where else would you apply it — [[2026-behavior-prompting-policy-demonstrations-as-prompts]]'s demo prompts? Language-conditioned VLAs that ignore instructions? What would you do next from here?
- [ ] Goal-driven (interfaces): for your agenda, rank the task-specification interfaces now on the table — language (LingBot-VA), robot-demo prompt (BPP), human-video prompt (Zero-WAM), test-time adaptation (WAM-TTT, ref [66]) — by deployment cost of acquiring the prompt vs generalization bought. Which do you actually want on a robot?
- [ ] Scaling (Sutton): 8.6K generated tasks buys 46.95% on 7 unseen tasks, and ICL-without-pretraining already gets 36.36%. Does the curve bend with 10× more generated tasks, or does the video-generator's diversity bound bind first?

## Q&A log
2026-08-29 — Ingested via /read-paper (effort ~high). Source: arXiv HTML v2 (§1–3.4 read directly; §4–6 + tables extracted via verifier fetch of same HTML). Web-checked the neighbouring WAMs the user asked to compare (DreamZero 2602.15922, EgoWAM 2607.08436, Fast-WAM 2603.16666, LingBot-VA 2601.21998 / 2607.08639). No code repo found (project page only).

**Q: What's interesting vs recent WAMs (DreamZero, EgoWAM, Fast-WAM, LingBot-VA)?** (2026-08-29)
The field's WAM question has been "does the world branch pay for itself, and how do we afford it": LingBot-VA built the causal video+action substrate; Fast-WAM showed test-time future imagination can be *dropped* (train-time supervision is what matters); Flash-WAM distilled the steps; DreamZero showed the world branch buys zero-shot *visual-domain* robustness and absorbs action-free video. Zero-WAM's distinct answer: the world branch is an **interface** — because the model predicts futures, a human video can specify an unseen task in-context, and the action head (inverse dynamics) never needs to see the prompt at all. Its second novelty is generating the human side of human-robot pairs *from* robot data (opposite of EgoWAM and Do-as-I-Do, which start from real human video). Caveats logged in the take-prompts: attribution (task-balanced data alone = +22 pts) and synthetic-prompt ceiling. Notably, in ICL mode language is *disabled* — human video replaces, not augments, the instruction.
