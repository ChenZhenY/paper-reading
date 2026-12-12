---
title: "Steerable Visual Representations"
short: "SteerViT"
authors: [Jona Ruthardt, Manu Gaur, Deva Ramanan, Makarand Tapaswi, Yuki M. Asano]
year: 2026
venue: ECCV 2026 (Oral)
summary: "Injects text into a frozen ViT via zero-init gated cross-attention every other block, trained only on patch-level referential segmentation; 21M params make DINOv2 features prompt-steerable."
url: https://arxiv.org/abs/2604.02327
pdf: https://arxiv.org/pdf/2604.02327
html: https://arxiv.org/html/2604.02327v2
code: https://github.com/manugaurdl/SteerViT
topics: [visual-representations]
status: skimmed
rating:
related: [2026-pi-0-7-steerable-generalist-robot-model, 2026-behavior-prompting-policy-demonstrations-as-prompts, 2026-zero-wam-in-context-world-action-modeling]
added: 2026-09-27
---

# Steerable Visual Representations

## Key insights
Contribution: can language change *what a vision encoder encodes*, not just how its outputs are pooled? Yes — put text **inside** the ViT (Flamingo's gated cross-attention, direction inverted: patch tokens query text), and the frozen backbone's mid-layer features reorganize around the prompt. Two non-obvious moves: (1) a **zero-init tanh gate** per layer makes the model exactly DINOv2 at step 0 and gives a continuous inference-time **steering knob** ω, with ω≈0.6 *beating* the base on representation quality; (2) a **patch-only** grounding loss is enough — the CLS token is never trained, yet its attention and global embedding move (steering propagates through the frozen backbone).

## Implementation & results
DINOv2 ViT-B/14 + frozen RoBERTa-L; 6 cross-attn blocks (every other layer); **21M** trainable. Loss: soft CE between a linear head's softmax over the patch grid and per-patch foreground fraction ([§3.2](https://arxiv.org/html/2604.02327v2#S3.SS2)). Data: RefCOCO/+/g, VG, LVIS, Mapillary — 2.28M pairs; ~84 H100-h. **CORE** (small inpainted objects in cluttered scenes) acc@1 **96.0** vs DINOv2 43.7, FLAIR 81.3, InternVL3-1B ~47; MOSAIC CLS-attention PR-AUC **50.2 vs 14.3**; MVTec zero-shot **82.1 PRO**. Retention: FG linear probe 89.0→87.7, ADE 53.7→55.4. Ablations ([Table 2](https://arxiv.org/html/2604.02327v2#S4.SS3)): **late fusion nearly matches on CORE (93.3) but collapses on fine-grained PODS (36.6 vs 58.1)**; no gate −11 PODS; works on SigLIP/MAE ([Table 3](https://arxiv.org/html/2604.02327v2#S4.SS7)).

## How this relates to what I've read
**Contribution type: implementation of a clean idea** (early, gated text→vision fusion) plus a benchmark (CORE). First **vision-representation** paper in the DB — area `vision` minted; nothing here is "same-method". The links are to the *conditioning* thread in robotics:

- **Different meaning of "steerable" than [[2026-pi-0-7-steerable-generalist-robot-model]].** π₀.₇ steers the *policy* by conditioning the VLA on subtask text/subgoal images with dropout — the vision encoder still sees the scene query-agnostically and the LLM must fish out what matters. SteerViT steers the *encoder*: the same image yields different patch/CLS features per instruction. Complementary layer; the obvious splice is the human's idea 1 below.
- **Same "prompt reshapes the representation" move as [[2026-behavior-prompting-policy-demonstrations-as-prompts]] and [[2026-zero-wam-in-context-world-action-modeling]], but the prompt is language and the target is the visual backbone**, not the policy's context. BPP/Zero-WAM specify *which task*; SteerViT specifies *which pixels/semantics count* — a finer-grained lever those two don't have.
- **Early-vs-late fusion result is the transferable lesson**: late fusion suffices for "which object" (CORE) but not "which attribute of this object" (PODS). Any VLA whose vision tower is frozen and fused late (most of them) is on the losing side of that table when fine-grained grounding matters.

Deep links: architecture/gate [§3.1](https://arxiv.org/html/2604.02327v2#S3.SS1); CORE [§4.1](https://arxiv.org/html/2604.02327v2#S4.SS1); steering knob + Table 2 [§4.3](https://arxiv.org/html/2604.02327v2#S4.SS3); PODS coarse-prompt failure [§4.4](https://arxiv.org/html/2604.02327v2#S4.SS4).

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->

**Initial ideas (Zhenyang — from prompt, 2026-09-27)** 🟢 — *your words, recorded; edit/expand freely.*
- **Idea 1 — SteerViT for VLAs:** language → steerable visual features → better action. Let the instruction steer the vision encoder before the policy ever sees the features.
- **Idea 2 — steer vision with *action*:** apply the same mechanism but with the action (instead of text) as the prompt into the visual encoder. Caveat (yours): causally maybe not right — the action is what we're trying to produce.

**Open prompts** (🟡 — mine to provoke, yours to answer; mark 🟢 when done):
- [ ] **Idea 1, sharpened (goal-driven):** what would the grounding loss be? SteerViT needs *patch-level* referential masks (RefCOCO etc.); robot data has instruction + trajectory, no masks. Options: (a) reuse the pretrained SteerViT adapter zero-shot and just feed the task instruction (free, but its prompts are noun-phrases, not "put the mug on the shelf"); (b) supervise the gate through the action loss end-to-end (does the steering survive without a dense target?); (c) synthesize masks from an open-vocab segmenter on the instruction's nouns. Which one, and does Table 2's late-vs-early gap even matter for manipulation, where "which object" (late fusion is fine) dominates over "which attribute"?
- [ ] **Idea 2, un-confounded (creative):** the causal knot loosens if the "action" is the *previous* chunk or the *planned* chunk from a first denoising pass — "given what I'm about to do, what should I look at?" — i.e. an iterative perceive→plan→re-perceive loop, or a gaze/attention model in disguise. Is that different from what action-chunked policies already do implicitly with cross-attention to visual tokens (cf. [[2026-behavior-prompting-policy-demonstrations-as-prompts]])? What's the experiment that shows action-steered features beat action-attended features?
- [ ] **Weakest claim (critical):** CORE is built from FLUX-inpainted objects on SUN397 scenes, and random-prompt conditioning drops SteerViT by −48 — the model is strongly prompt-*dependent*, and the benchmark rewards exactly that. Coarse prompts underperform vanilla DINOv2 on PODS. In a VLA, instructions are often coarse ("clean the table"). Does the ω knob save you, or do you need ω-scheduling per instruction specificity?
- [ ] **Does it scale, or is it a frozen-backbone patch? (Sutton):** 21M params and 84 GPU-hours on a *frozen* DINOv2 is the pitch — but the same result at scale is just "train a VLM whose vision tower isn't frozen." Is early gated fusion a lasting architectural idea, or a compute-constrained stand-in for end-to-end multimodal pretraining that a Gemma-3-class VLM (as in π₀.₇) already subsumes?
- [ ] **What steers the CLS? (critical, mechanistic):** the CLS token is never trained and only moves because patch tokens change under it. That's the mechanism your idea 1 relies on if the policy reads pooled features. Is the effect robust, or an artifact of DINOv2's CLS-attends-to-salient-patches behaviour that a different backbone wouldn't reproduce (MAE's 74.9 vs DINOv2's 96.0 on CORE hints it's backbone-dependent)?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-09-27 — extraction (effort: med).** Sources: project page `jonaruthardt.github.io/project/SteerViT` + arXiv HTML `arxiv.org/html/2604.02327v2` (read via a subagent; appendix bodies 0.B–0.D truncated in the fetch, so objective/scaling/FFN ablations are unverified). Venue ECCV 2026 Oral per project page. No explicit limitations section in §5; failure modes taken from §4.1 (random-prompt −48.3) and §4.4 (coarse prompt < DINOv2). Deep-link anchors follow latexml numbering (§3.1→S3.SS1, §4.3→S4.SS3) and were not click-verified. **Topic/area call:** minted area `vision` and topic `visual-representations` — first non-robotics, non-LM, non-generative paper; `sam` may migrate here under `/reorganize`. Human's two ideas recorded verbatim under Your take and marked 🟢; prompts below them sharpen rather than restate. Pass 2 only; pass 3 (`/go-deeper`) outstanding.
