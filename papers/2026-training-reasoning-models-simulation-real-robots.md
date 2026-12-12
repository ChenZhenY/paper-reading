---
title: "Training Reasoning Models in Simulation to Natively Use Real Robots"
short: "PEAR"
authors: [Jiaming Tang, Zhuoyang Zhang, Junxian Guo, Fangzhou Zhao, Yilong Zhao, Zekai Li]
year: 2026
venue: preprint
summary: "Trains a 27B reasoning model with simulation-only Robot-Use RL to emit robot actions as text, transferring to real robots without demonstrations."
url: https://mit-han-lab.github.io/pear-blog/
pdf: https://arxiv.org/pdf/2611.18562
html: https://arxiv.org/html/2611.18562
code:
topics: [robot-use-agents, reinforcement-learning, robotic-manipulation, llm, test-time-scaling]
status: skimmed
rating:
related: [2026-flashrobo-realtime-reasoning-policy, 2026-pi-0-7-steerable-generalist-robot-model, 2026-test-time-gradient-guidance-flow-policies-rl, 2026-behavior-prompting-policy-demonstrations-as-prompts, 2026-zero-wam-in-context-world-action-modeling, 2025-sonic-supersizing-motion-tracking-humanoid]
added: 2026-11-15
---

# Training Reasoning Models in Simulation to Natively Use Real Robots

## Key insights
Contribution: PEAR post-trains robot control into a reasoning LM as a **text-action interface**: cameras/state in, CoT plus JSON pose out, reward only simulated task success. The non-obvious bet is that sparse-success RL can bootstrap from a base model with ~2% success because easier LIBERO suites give enough reward, then curriculum transfers to harder Long/RoboDojo tasks. Unlike VLA heads, demo prompts, or motion-token controllers, the model itself stays the planner/perceiver/action writer; language grounding is preserved while avoiding SFT on task demonstrations, but the price is slow pose-by-pose control.

## Implementation & results
Qwen3.8-27B observes three cameras + arm state, reasons, and outputs JSON end-effector poses; IK/controller executes them, with no planner, tool harness, or skill library ([§1](https://mit-han-lab.github.io/pear-blog/#how-it-works)). RL uses GRPO/DAPO-style rollout training in LIBERO and RoboDojo simulation, no demos ([§2](https://mit-han-lab.github.io/pear-blog/#robot-use-reinforcement-learning), Appendix). LIBERO rises 1.6%→74.4%; new-instruction tasks 57.4% vs π0.5's 0.75%; RoboLab-120 reaches 37.3%; real dual-arm YAM succeeds 18/30 trials after sim-only training. General reasoning/coding/vision benchmarks show no measurable loss; xhigh reasoning costs ~4.3s/round on GB300.

## How this relates to what I've read
**Contribution type: implementation of a new robot-control interface plus post-training recipe.** Against [[2026-pi-0-7-steerable-generalist-robot-model]], PEAR is the opposite of a specialized flow-action VLA: the same reasoning LM directly writes robot actions as text, so language grounding is native but control is slow and single-pose. Against [[2026-behavior-prompting-policy-demonstrations-as-prompts]] and [[2026-zero-wam-in-context-world-action-modeling]], task specification is ordinary language rather than a demo or human video prompt; the adaptation happens in RL post-training, not at test-time prompting. Against [[2026-test-time-gradient-guidance-flow-policies-rl]], both use RL to push beyond imitation, but QGF keeps the policy frozen and spends inference compute through a critic; PEAR changes the model weights and spends inference compute as long CoT. It also contrasts [[2025-sonic-supersizing-motion-tracking-humanoid]]: SONIC hides a slow high-level driver behind a fast frozen controller, while PEAR lets the LM drive pose-by-pose, making reasoning visible but control-rate poor. Key claims: no harness / text actions ([§1](https://mit-han-lab.github.io/pear-blog/#how-it-works)); robustness to new instructions/layouts ([§3](https://mit-han-lab.github.io/pear-blog/#robustness-and-instruction-following)); sim-to-real ([§4.2](https://mit-han-lab.github.io/pear-blog/#sim-to-real)); general-skill retention ([§5](https://mit-han-lab.github.io/pear-blog/#stays-a-general-model)).

## 🟡 Your take (open)

**Initial take (Zhenyang, from prompt, 2026-11-15)** 🟢
- 通过让语言模型进行 RL 学习，学会怎么操作机器人是一个比较高效的方法，可以通过语言直接控制机器人，同时避免大量的计算成本，或者 overfit 的问题。

**Open prompts** (🟡 — mine to provoke, yours to answer):
- [ ] Critical: the paper says "no demonstrations," but pays ~50k H100-equivalent GPU-hours and still needs simulators, prompts, IK/controllers, and rewardable tasks. Which cost is actually avoided: real robot data, SFT overfitting, policy architecture work, or deployment compute?
- [ ] Critical: does pose-by-pose JSON action scale beyond slow tabletop tasks? If the model cannot plan chunks reliably, is the approach a bridge to native robot agents or a dead end until action abstraction improves?
- [ ] Creative: what would you try next from here — distill long CoT robot-use traces into a faster VLA, add reward for shorter reasoning, or make the action interface hierarchical like [[2025-sonic-supersizing-motion-tracking-humanoid]]'s token API?
- [ ] Goal-driven: for your modality/control agenda, is PEAR evidence that language should remain the central control interface, or just that RL can restore language grounding lost by demo-SFT VLAs?
- [ ] Generalization: the strongest comparison is π0.5 collapsing on new tasks in the same scene. Would this survive a fairer baseline: π0.5-style model plus language-robust post-training, evaluated with the same prompt and effort budget?

## Q&A log
- **2026-11-15 — ingested via `/read-paper` (effort: med).** Source: project page capture from `https://mit-han-lab.github.io/pear-blog/`. No arXiv/PDF URL was visible in that capture, so `pdf`/`html` were left blank. Deep links use project-page section anchors and may depend on the site's heading IDs. User's Chinese takeaway recorded verbatim under **Your take**.
- **2026-12-07 — arXiv filled in from the FlashRobo citation** (`arXiv:2611.18562`). Not re-read. Follow-up note: [[2026-flashrobo-realtime-reasoning-policy]].
