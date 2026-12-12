---
title: "TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models"
short: TouchWAM
authors: [Jianyi Zhou, Yunhao Li, Jiangbo Pei, Feiyang Hong, Maosheng Sun, Kai Tang]
year: 2026
venue: preprint
summary: "A tactile flow stream on 67 shared regions joins a video–action model; a reflex corrects the chunk when measured touch leaves the prediction."
url: https://arxiv.org/abs/2612.09653
pdf: https://arxiv.org/pdf/2612.09653
html: https://arxiv.org/html/2612.09653
code: https://github.com/PhanesAI/TouchWAM
topics: [world-models, tactile-sensing, robotic-manipulation, diffusion-models, real-time-control]
status: skimmed
rating:
related:
  - 2026-unified-4d-world-action-modeling
  - 2025-mimic-video-video-action-models
  - 2026-contact-grounded-policy-visuotactile
  - 2026-tactx-shared-tactile-representations
  - 2026-decade-of-action-to-interaction
added: 2026-12-12
---

# TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models

## Key insights
Contribution: how does one world-action model train on dexterous touch when every hand, sensor, and human video is a different format? Touch is not a fixed conversion. One encoder maps images, deformation, and force onto 67 regions, four tokens each; shared physical heads do the alignment — a force readout fit on deformation reads a glove at r>0.99. Sensorless video joins that latent as a dimensionless intensity on vertices with contact probability above 0.5, not as newtons. The model predicts the latent; a sim-trained reflex opens when measurement leaves the prediction and rewrites the rest of the chunk.

## Implementation & results
The large margins are on the two suites with no touch: HandsOn 43.0 vs 29.1, DexJoCo 80.4 vs 65.3. Touch's own gap is smaller — Bench2Dex 69.3 vs 63.9 without the stream, and four real contact tasks 48.8 live vs 37.5 with input masked. Unification is what keeps the last hours useful: real success 60.1% vs 50.3% in native formats, hand-joint error down 32%. Thirty demos of an unseen hand beat native-format pretraining given 50 (57.5 vs 51.0). The reflex is sim-only: a 4×-weight push is held in 38.3% vs 24.3%; on DexJoCo, 53.1→62.0, and replanning without the correction adds nothing.

## How this relates to what I've read
**Contribution type: unification + implementation.** The video–action backbone is OpenWAM on Wan2.2; the delta is a third flow that can be missing, plus a gate on its prediction.

- **Same deploy choice as [[2025-mimic-video-video-action-models]], opposite use of the extra modality.** Both skip decoding the future at runtime. mimic-video's video branch is a frozen feature extractor (best at pure noise). TouchWAM still denoises future touch, and that prediction is the reference a reflex compares to the measurement. [[2026-unified-4d-world-action-modeling]] spends the extra modality on RGB-D fidelity and early action decode; here the extra modality is contact, and actions read only the clean tactile history ([§4.2, eq. 7](https://arxiv.org/html/2612.09653v1#S4.E7)).
- **Predict touch, then act — different inversion from [[2026-contact-grounded-policy-visuotactile]].** CGP folds predicted tactile into the policy output through a learned map onto a compliance reference. TouchWAM's chunk is the plan; the residual measured−predicted opens a separate module, trained in MuJoCo to imitate a privileged teacher, which adds a correction and asks for a new plan. Opening the gate and only replanning did nothing (Table 14).
- **Alignment is a shared physical head, not a paired contrastive batch.** [[2026-tactx-shared-tactile-representations]] *(queued)* puts simultaneous contacts from different sensors into one 16-d latent. TouchWAM never needs that pair: region address plus one force head, and a readout transfers (r>0.99 glove↔deformation; 0.87–0.98 onto an XHand1 the encoder never trained on) ([§6.7](https://arxiv.org/html/2612.09653v1#S6.SS7)). Estimated human touch is a third source — 4,500 of the 5,029 touch hours — and it does not train the encoder.
- **A concrete probe for [[2026-decade-of-action-to-interaction]], on one hand, for one chunk.** Predicted touch is the expectation; the gate is the test; the correction is mid-chunk steering (median 67 ms after a push). The fix is not packaged for another robot, and the reflex never leaves simulation. [[2026-robotac-scalable-tactile-sensor-simulation]] and [[2025-taccel-gpu-tactile-simulation]] *(both queued)* are the unread alternative: render the gel. Here human touch is estimated from RGB, and deformation maps are rendered only so the reflex's teacher has a sensor.

Deep links: regions and shared heads [§2.1](https://arxiv.org/html/2612.09653v1#S2.SS1); video labels [§3.3](https://arxiv.org/html/2612.09653v1#S3.SS3); reflex [§4.5](https://arxiv.org/html/2612.09653v1#S4.SS5); formats vs native scale [§6.2, Fig. 12](https://arxiv.org/html/2612.09653v1#S6.F12); touch ablation [§6.5](https://arxiv.org/html/2612.09653v1#S6.SS5); reflex numbers [§6.6](https://arxiv.org/html/2612.09653v1#S6.SS6).

## 🟡 Your take (open)
<!-- AI leaves sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->

- [ ] Critical: the two biggest wins, HandsOn and DexJoCo, have no tactile signal, and Transfer-16 without demos is 1.1%. Touch's own ablation is +5.4 on Bench2Dex and +11.3 on four real tasks. Is this a tactile model, or a dexterous format-unification model that carries a touch stream? What comparison would make touch the reason for the headline?
- [ ] Critical: TouchAnything-v2's Full F1 is 54%, the intensity has no newtons and no shear, and those labels are most of the touch hours — while the encoder never trains on them. Does that teach when and where contact happens, or a false force the reflex will trust?
- [ ] Critical (Sutton): native joint order stalls as data grow, and 41% of finger side-swing signs disagreed with one convention. Is the 24-slot anatomy a precondition scale still needs, or human structure a bigger model will route around?
- [ ] Creative: "replan only" added nothing; the correction did. What would you do next — hang that gate on [[2026-contact-grounded-policy-visuotactile]]'s predicted tactile, or on [[2026-forceharness-turning-force-into-action]]'s force quantities, and drop the 6B backbone?
- [ ] Goal-driven: [[2026-decade-of-action-to-interaction]] wants a fix robot A can hand to robot B. This reflex rewrites one chunk on one simulated hand. [[2026-tactx-shared-tactile-representations]] and [[2026-robotac-scalable-tactile-sensor-simulation]] are the other candidates for that object. Which one would you actually pass?

## Q&A log
- **2026-12-12 — `/read-paper`, effort med.** HTML `2612.09653v1`; anchors checked (`S2.SS1`, `S3.SS3`, `S4.SS5`, `S4.E7`, `S6.F12`, `S6.SS5`, `S6.SS6`, `S6.SS7`). Code `PhanesAI/TouchWAM`; project page `touchwam.phanes-ai.com`. GPT-6 Astra on Bench2Dex is a different protocol (Full channel, 3 episodes, 10× budget) — not used as a result above. HandsOn agents are 10 episodes vs 100.
