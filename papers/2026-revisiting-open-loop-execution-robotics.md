---
title: "Revisiting Open-Loop Execution in Robotics: Toward Reactive, Higher-Performing Policies"
short: "LongCtx"
authors: [Michael Zeng, Abhinav Agarwal, Ajay Bati, Brian Lee, Siddharth Ancha, Russ Tedrake]
year: 2026
venue: preprint
summary: "Open-loop chunking mainly lets short-context policies imitate non-Markovian demonstrations; with enough context and data, fully closed-loop reactive policies win."
url: https://arxiv.org/abs/2608.15938
pdf: https://arxiv.org/pdf/2608.15938
html: https://arxiv.org/html/2608.15938v2
code: https://github.com/Michaelszeng/Revisiting-Open-Loop-Execution-in-Robotics
topics: [action-chunking, non-markovian, study]
status: read
rating:
related: [2026-why-action-chunking-improves-behavioral-cloning, 2025-real-time-chunking-action-flow-policies]
added: 2026-08-30
---

# Revisiting Open-Loop Execution in Robotics: Toward Reactive, Higher-Performing Policies

## 🟢 Your take (2026-08-30)

> my recent fav paper! so well-written, and i like the markovian/non-markovian expert dataset construction.

**tl;dr:** Same thesis as [[2026-why-action-chunking-improves-behavioral-cloning]] — chunking allows imitation of non-Markovian demonstrations. But better conclusion: if you can accumulate enough causal context, you no longer need open-loop chunking(!)

- Coherent with the UCB one ([[2026-why-action-chunking-improves-behavioral-cloning]]) — they show chunking works via non-Markovian expressivity + implicit ensembling, and delayed policies capture most of it. MIT's recent-frame dropout w/ double encoder is basically that delayed policy.
- Overall this paper makes a much more principled study of non-Markovian dynamics, specifically because they introduce non-Markovian *behaviors* (like hidden state) other than delay.
- They also consider the effect on HG-DAgger, not just BC.
- The snipped quote is a key insight for all of GEAR:
  > "because increasing context length substantially expands the policy's input space, increasing risk of encountering out-of-distribution inputs during rollout, we hypothesized that increasing dataset size would continue to improve performance at low execution horizons" ([§5.2](https://arxiv.org/html/2608.15938v2#S5.SS2))

  Larger datasets allow you to learn from larger contexts (combinatorics of the input space get larger with larger context, which requires more data) — which implies that in-context learning and higher-reactivity (speed, precision, etc.) have the *same* prescription: **scale the dataset and the number of FLOPs you spend inferring each action.**
- IMO this is the most exciting paper I've read in a while, because it unintentionally (as far as I can tell) proposes a mechanism for the robotics scaling hypothesis.

**Training tricks to steal:**
1. Longer context with random obs-frame dropout (double encoder; drop the recent-frame features to a learned null token, p=0.3).

## Key insights
Why do long open-loop horizons help imitation? Because short-context policies can't imitate **non-Markovian demonstrations** — and that dominates compounding error. The design move: matched scripted experts where non-Markovianity is *injected* (hidden latent plans, sticky FSM timers, cyclic alignment loops — hidden state, not just delay). Markovian data → success falls monotonically with T_exec, fully closed-loop is best; [re-injecting the behaviors restores the inverted-U](https://arxiv.org/html/2608.15938v2#S4.SS1.SSS2). Compounding errors dominate only when data-starved ([100 demos](https://arxiv.org/html/2608.15938v2#S4.F5)). Punchline: once context covers the non-Markovian span *and data scales with it*, open-loop stops paying — [the most reactive policies win](https://arxiv.org/html/2608.15938v2#S5.SS2).

## Implementation & results
Image diffusion policies, T_exec 1–15, To 2–20; four sim tasks (FurnitureSim one-leg, Push-T, GearInsertion, Kitchen) + two real bimanual tasks (pill dispense, baggie). Long context via cross-attention U-Net + **double encoder**: separate short-range (last 2 frames) and long-range encoders, with p=0.3 dropout replacing short-range features by a learned null token so the policy must exploit long context ([App. F](https://arxiv.org/html/2608.15938v2#A6)). At 200 demos, long-context reactive policies still lag; at 1000 they win — 93.2% vs 90.6% for the best short-context policy ([Fig. 8](https://arxiv.org/html/2608.15938v2#S5.F8)). [HG-DAgger doesn't remove](https://arxiv.org/html/2608.15938v2#S4.F6) short-context replanning ambiguity (corrections remain non-Markovian). Real robot: To 2→8 shifts T*_exec from 8 to 2.

## How this relates to what I've read
Same-thesis, concurrent with [[2026-why-action-chunking-improves-behavioral-cloning]] — but where UCB *diagnoses* via the delayed-policy probe and adds implicit ensembling, this paper *constructs* the cause (injectable non-Markovian behaviors, incl. hidden state that no fixed delay can capture) and lands the stronger prescription: long-context closed-loop policies beat any open-loop horizon, given data. It reframes the entire real-time-control cluster: [[2025-real-time-chunking-action-flow-policies]] and descendants engineer *around* open-loop chunk boundaries; if reactivity + long context is the destination, RTC-style freeze-and-inpaint becomes a transitional latency fix, not the paradigm. Also contradicts the Zhang et al. compounding-error reading of Tool Hang (their footnote: data-starved regime / success-filtered expert).

## 🟡 Open threads (yours)
- [ ] Critical: the injected non-Markovian behaviors span ≤~30 frames by construction — context can cover them. Real human non-Markovianity (task-level plans, preferences) may span the whole episode; where does "accumulate enough causal context" stop being feasible and hierarchical/latent-plan inference take over?
- [ ] Scaling: 93.2 vs 90.6 at 1000 demos is the load-bearing number for the scaling-hypothesis reading — what curve (context length vs demos vs success) would confirm the mechanism, and does it hold for VLA-scale models rather than U-Net diffusion policies?
- [ ] Goal-driven: if reactivity and ICL share one prescription (data + per-action FLOPs), what's the cheapest GEAR-internal experiment that tests the frame-dropout double encoder at scale?

## Q&A log
2026-08-30 — Ingested via /read-paper (effort med) together with [[2026-why-action-chunking-improves-behavioral-cloning]]; your take recorded at top (verbatim, lightly organized). Source: arXiv abs (Zeng, Agarwal, Bati, Lee, Ancha, Tedrake; v2 2026-08-19, preprint) + HTML v2 read by a subagent (S3 expert definitions, S4 Markovianity + compounding-error experiments, S5 long-context results + double encoder, A4 HG-DAgger). Fetch truncated before Table 1's exact real-robot numbers and §6 — re-derive from the live link if needed. Project page: revisiting-open-loop-action-chunking.github.io.
