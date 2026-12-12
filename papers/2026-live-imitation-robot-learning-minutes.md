---
title: "Live Imitation: Robot Learning in Minutes"
short: "Live Imitation"
authors: [Aneesh Muppidi, Lars Ankile, John Hua Yao, Ajay Sridhar, Ji Woong Kim, Chelsea Finn]
year: 2026
venue: preprint
summary: "Clones only successful human actions, and keeps training off the query path so deployed weights stay a median of 115 ms old."
url: https://aneeshers.github.io/live-imitation/
pdf: https://aneeshers.github.io/live-imitation/assets/live_imitation.pdf
code: https://github.com/Aneeshers/live-imitation
topics: [time-efficiency, real-time-control, robotic-manipulation]
status: skimmed
rating:
related:
  - 2025-sail-faster-than-demonstration-imitation
  - 2025-real-time-chunking-action-flow-policies
  - 2026-realtime-vla-v2-fast-smooth-accurate
  - 2026-cleo-robot-use-to-robot-dev
added: 2026-12-07
---

# Live Imitation: Robot Learning in Minutes

## Key insights
Contribution: if the clock starts at power-on, what should learning optimize? Policy lag — how old the weights are when the operator corrects them. Imitation clones only human actions from successful episodes; autonomous steps and failures stay for optional RL. After 30 offline demos, new interventions are 4.6% of each batch against 22% from scratch, and sampling them at 22% erases the pretraining edge. At matched samples, updating throughout collection hits 100% on paper and wine, against 69% and 75% for 4-minute retrain rounds.

## Implementation & results
Two A40s collect, train, and serve at once. A faster training step makes a query wait behind it, so inference is one persistent CUDA kernel on a high-priority stream and the host pauses training dispatch before each request (every 200 ms; chunk 5, execute 4). Encoder forward/backward 81→27 ms; serving throughput ~2,300→6,800–7,700 samples/s; median query 18.4→11.8 ms; median weight age 115 ms. Seven tasks reach 88–100% in 17–40 min from power-on; photo and needle, 63–69% within an hour with IDQL or residual RL. Matched online time: +12 to 25 points over the best baseline, in 2.9–6.5× less wall-clock.

## How this relates to what I've read
**Contribution type: a new objective, implemented as a system.** Human-gated DAgger and a diffusion policy are not new. The move is to score the pipeline by minutes from power-on, then delete the offline stage and the retraining round because both show up on that clock.

- **A different clock from the real-time cluster.** [[2025-sail-faster-than-demonstration-imitation]] re-times a finished policy faster than its demos. [[2025-real-time-chunking-action-flow-policies]] hides inference latency inside a chunk. [[2026-realtime-vla-v2-fast-smooth-accurate]] serves a trained VLA. Live imitation's clock includes demonstration collection, idle GPU, and retraining. The shared mechanism is the chunk request: the next chunk is asked one step early and the already-committed action is skipped (H=5, E=4). What those notes do not have is publishing new weights at every query while the same GPUs keep training.
- **Opposite path to a fast policy from [[2026-cleo-robot-use-to-robot-dev]].** Cléo gets a ~45 ms student by rebuilding the scene in sim and leaving the human out. Live imitation keeps the operator on the real robot for 17–40 minutes and accepts weights that are 115 ms old. Same desire — a policy that runs at 1× soon — two clocks.
- **Mulligan** (Ankile, Muppidi, Finn, et al., 2026, cited, not in the DB) still spends a fixed budget of supervised episodes and retrains between rounds. This paper's Q2 says those rounds waste the intervention, because the operator keeps correcting mistakes the policy could already have absorbed.

Deep links (PDF pages; no arXiv HTML): the clock vs samples ([p.2](https://aneeshers.github.io/live-imitation/assets/live_imitation.pdf#page=2)), the loss and the 115 ms lag ([p.5](https://aneeshers.github.io/live-imitation/assets/live_imitation.pdf#page=5)), why a faster kernel waits longer ([p.25](https://aneeshers.github.io/live-imitation/assets/live_imitation.pdf#page=25)), dilution 4.6% vs 22% ([p.29](https://aneeshers.github.io/live-imitation/assets/live_imitation.pdf#page=29)).

## 🟡 Your take (open)

**Initial take (Zhenyang, from the request, 2026-12-07)** 🟢 — *your words.*
- New concept / metric: quantify wall-clock time instead of sample efficiency.
- Based on this, build a system (including the kernel) to asynchronously collect, train, and serve the model.
- Implication and the thought to sit with: what data is useful?
- New capability: fast deployment.
- Very good paper.

**Open prompts** (🟡 — unanswered):
- [ ] **Critical — which comparison is the result?** The 2.9–6.5× wall-clock gap charges the baselines for ~15–48 min of demos plus ~45 min of offline training. At matched online time the gap is +12 to 25 points, and on pour wine Online HG-DAgger reaches 50% in fewer online steps (7.3k vs 8.0k). If both methods started at power-on on the same kernel, which number do you expect to remain?
- [ ] **Critical — does "minutes" require this net?** The kernels are one ResNet-34, 128×128, 14-DoF, chunk 5, sm_86, two A40s. The stock JAX learner is the same algorithm at under half the throughput and about twice the query time. Does the capability survive a VLA you cannot fuse into one persistent kernel?
- [ ] **Your question, still open — what data is useful?** The paper's rule: clone human actions on successes only; keep failures and autonomous steps for the critic; upweight new interventions so they are not 4.6% of the batch. Once the policy is no longer random, do autonomous successes and near-miss failures belong in the imitation buffer?
- [ ] **Creative — the dilution fix.** Sampling new interventions at 22% makes the offline-pretrained policy match training from scratch. So the hour of demos is recoverable by reweighting. Would you rather start from a foundation model and upweight interventions, or is random-from-power-on the point?
- [ ] **Goal-driven — which clock, next to [[2026-cleo-robot-use-to-robot-dev]]?** Cléo spends the human budget in simulation and deploys a 45 ms student. This spends 17–40 minutes of kinesthetic correction and deploys weights 115 ms old. For a new task on your robot, which clock do you start?

## Q&A log
- **2026-12-07 — ingested via `/read-paper` (effort: med).** Project page `https://aneeshers.github.io/live-imitation/` is JS-rendered; text taken from `content.js` and `assets/results.js`. Paper PDF `assets/live_imitation.pdf` (32 pp, produced 2026-12-07, no arXiv id on the page). Kernel doc `docs/KERNELS.md` read; it matches Appendix B and adds the porting constraints. No `html:` field. Deep links are PDF page numbers. Human's four points recorded under **Your take**. Pass 2 only; `/go-deeper` outstanding.
