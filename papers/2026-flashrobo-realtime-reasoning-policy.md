---
title: "FlashRobo: Your VLM is a Robot Policy via Real-Time Reasoning"
short: FlashRobo
authors: [Xiyuan Yang, Lingjie Chen, Pinxin Liu, Shentao Yang, Tianxin Wei, Chenyue Li, Xuying Ning, Yuejia Li, Jing Lyu, Jianshu Zhang, Bingxuan Li, Rui Pan, Hanghang Tong, Jingrui He, Zhenyu Liao]
year: 2026
venue: technical report
summary: "Among 8 rollouts, the shortest success scores 1 and length is penalized only after half the group succeeds, cutting PEAR to 1.36k tokens."
url: https://xiyuanyang45.github.io/FlashRobo/
pdf: https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf
code: https://github.com/xiyuanyang45/FlashRobo
topics: [robot-use-agents, real-time-control, test-time-scaling, reinforcement-learning, robotic-manipulation]
status: skimmed
rating:
related:
  - 2026-training-reasoning-models-simulation-real-robots
  - 2026-cleo-robot-use-to-robot-dev
  - 2026-envisioning-agentic-robotics
  - 2025-real-time-chunking-action-flow-policies
added: 2026-12-07
---

# FlashRobo: Your VLM is a Robot Policy via Real-Time Reasoning

## Key insights
Contribution: PEAR's binary success reward pays a 3,000-token success the same as a 30,000-token one. FlashRobo changes only the reward: among 8 rollouts of one scene, the shortest success scores 1, longer successes fall toward a floor, and that penalty stays off until more than half the group succeeds. A fixed token cost per decision stops the policy from looking shorter by taking more poses. The cut is 3.23k to 1.36k tokens per LIBERO decision, median 454. Against PEAR's published accelerated stack the three factors multiply to 3.4×.

## Implementation & results
LoRA-GRPO, 76 steps, 28 h on 8 H100s. At 128k, deltas versus their PEAR-27B re-run are +2.7, −1.8, +1.0, and +1.6 points (LIBERO 74.3%, LIBERO-Pro 63.6%, RoboLab 33.3%). The +4.4 point average is the 64k budget, where RoboDojo is +14.1. Their DFlash2, trained on this policy's rollouts, accepts 4.06 tokens per step, against 4.04 for the PEAR team's later drafter. The kernel is PEAR's, split so each of two GPUs holds half of every layer and swaps partial sums; one step is 4.6 ms versus SGLang's 8.2. Median LIBERO rate goes from 0.53 to 1.37 Hz. Re-timed replays, simulation only.

## How this relates to what I've read
**Contribution type: implementation on top of [[2026-training-reasoning-models-simulation-real-robots]].** Same Qwen3.8-27B, same JSON pose, same simulator. The piece that changes the policy is the gated length reward. A draft model and a megakernel were already PEAR's published deployment (747 tok/s, about 4.3 s per decision). FlashRobo's drafter matches the PEAR team's later retrain (4.06 vs 4.04). The systems piece is tensor-parallelizing that kernel across two GPUs. The headline 14× is the product of token cut, draft, and kernel, each measured alone, against PEAR with the accelerator off.

- **It is the experiment the PEAR note already asked for.** One open prompt there is to add a reward for shorter reasoning. This is that reward, with a gate so length is free on scenes the policy rarely solves, plus a per-decision token charge so it cannot cheat by emitting more actions.
- **Keeps the slow model in the loop, unlike [[2026-cleo-robot-use-to-robot-dev]].** Cléo deletes the frontier model at deploy time. FlashRobo keeps the chain of thought and tries to make one pose per decision reach about 1 Hz. Their own limit: the reasoning rate and the control rate stay coupled, because one decision is still one end-effector pose.
- **Capped scaling, as a training objective, next to [[2026-envisioning-agentic-robotics]].** The roadmap asks for better decisions under a deadline. The reward shortens the episode, not a single decision: median 454 tokens, mean 1.36k, so the tail still thinks for seconds. [[2025-real-time-chunking-action-flow-policies]] hides latency inside a chunk; the missing move they name is one round of reasoning that commits to several poses.

Deep links: the gated reward ([§3.1, p.4](https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf#page=4)), the 3.4× against the published stack ([§4, p.8](https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf#page=8)), one pose per decision ([§6, p.11](https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf#page=11)).

## 🟡 Your take (open)
<!-- AI leaves prompts unanswered. -->
- [ ] **Critical — which speedup is real?** 14× multiplies three factors measured on different machines against PEAR with speculative decoding and the kernel turned off. Versus PEAR's published stack the paper's own factor is 3.4×, and the 0.53→1.37 Hz figure is a replay of recorded episodes, not a closed loop. What measurement would make "above 1 Hz" a deploy claim?
- [ ] **Critical — is the drafter an add-on?** Acceptance length is 4.06 versus 4.04 for the PEAR team's later DFlash2, on the same architecture. Does component ② change the policy, or re-measure a drafter PEAR already released?
- [ ] **Critical — does the reward buy success, or fit a budget?** At 128k the gains sit near the noise (±2 points on LIBERO; RoboDojo −1.8). The +14.1 is RoboDojo at 64k, where PEAR's long traces get cut off. If you gave both policies the same wall-clock per episode instead of the same token cap, which gap remains?
- [ ] **Creative — one thought, several poses.** The paper says 1.37 Hz still moves one end-effector pose, so faster reasoning does not yet make smoother motion. Would you commit a chunk from one chain of thought, or hand the segment to a low-level controller the way [[2026-cleo-robot-use-to-robot-dev]] leaves a fast student?
- [ ] **Goal-driven — copy the gate?** Your note on [[2026-training-reasoning-models-simulation-real-robots]] wanted language control without the overfit of demo-SFT. This spends about 28 hours of LoRA to shorten that policy and still trails π₀.₅ on the tasks π₀.₅ was trained for (74.3% vs 96.9% on LIBERO). Is the gate the piece to copy, or is 1 Hz of one-pose text still the wrong regime?

## Q&A log
- **2026-12-07 — ingested via `/read-paper` (effort: med).** Sources: project page `https://xiyuanyang45.github.io/FlashRobo/` and the technical-report PDF linked from it. Code `https://github.com/xiyuanyang45/FlashRobo` not inspected past the page's directory map. No arXiv HTML; deep links are PDF pages and were not click-verified. PEAR was already a note (`papers/2026-training-reasoning-models-simulation-real-robots.md`); this note is the follow-up only. The arXiv id FlashRobo cites for PEAR, 2611.18562, was written onto that note's `pdf`/`html` fields. Pass 2 only.
