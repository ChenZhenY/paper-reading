---
title: "Envisioning Agentic Robotics"
short: "Agentic Robotics"
authors: [Grid Robotics]
year: 2026
venue: roadmap
summary: "Defines agentic robotics as S2/S1/S0 orchestration and evaluates embodied S2 via independent verification, live-world deadlines, cost profiles, and delegable-work levels."
url: https://grid-robotics-official.github.io/agentic-robotics-roadmap/?lang=zh
pdf:
html:
code:
topics: [agentic-robotics, robot-use-agents, real-time-control, test-time-scaling, robotic-manipulation]
status: skimmed
rating:
related: [2026-training-reasoning-models-simulation-real-robots, 2025-sonic-supersizing-motion-tracking-humanoid, 2025-real-time-chunking-action-flow-policies, 2026-realtime-vla-v2-fast-smooth-accurate, 2026-pi-0-7-steerable-generalist-robot-model]
added: 2026-11-15
---

# Envisioning Agentic Robotics

## Key insights
Contribution: what should "agentic robotics" evaluate beyond better action policies? This roadmap's answer is a functional split: **S2** decides/verifies, **S1** supplies skills/tools/code, **S0** keeps the body controlled. The useful delta is not another robot policy but an evaluation frame: separate intent satisfaction from call completion, keep the world running during inference, and report capability/cost as a profile instead of one score. The ladder of delegable work reframes progress from primitives to tasks, workflows, and standing roles — responsibility, not episode length, is the axis.

## Implementation & results
The roadmap defines execution paths: layered orchestration, direct control, code-as-policy ([Paradigm Shift](https://grid-robotics-official.github.io/agentic-robotics-roadmap/?lang=zh#paradigm-shift)). Its embodied-S2 profile covers knowledge, understanding, reasoning, tool use, memory, cross-embodiment, safety, efficiency plus cost, with three reporting rules: control what changes, keep the world running, verify independently ([Evaluation](https://grid-robotics-official.github.io/agentic-robotics-roadmap/?lang=zh#evaluation)). Snapshots show why: SafeSR 19.8%→0.7% when inference is real-time; text refusal 72%→18% after converting to robot actions. The benchmark audit is the result: standard suites cover single episodes, not workflow interdependence, persistence, or standing-role responsibility.

## How this relates to what I've read
**Contribution type: framework / evaluation agenda.** It sits above [[2026-training-reasoning-models-simulation-real-robots]]: PEAR is one S2-direct-control instance, while this roadmap asks how to attribute performance across model, harness, tools, verifier, and body. It formalizes the deadline problem that [[2025-real-time-chunking-action-flow-policies]] and [[2026-realtime-vla-v2-fast-smooth-accurate]] solve locally: the world should not pause while a model thinks, and observation age/deadlines must be reported. It also explains why [[2025-sonic-supersizing-motion-tracking-humanoid]] is structurally attractive: a fast S0/S1 controller lets S2 deliberate without stalling body control. Against [[2026-pi-0-7-steerable-generalist-robot-model]], it is a warning: "emergent" policy capability is insufficient if evaluation cannot distinguish task success, physical-effect verification, response latency, and delegated responsibility. Deep-link claims: S2/S1/S0 framework ([Reference Framework](https://grid-robotics-official.github.io/agentic-robotics-roadmap/?lang=zh#reference-framework)); capped scaling / deadlines ([Physical Constraints](https://grid-robotics-official.github.io/agentic-robotics-roadmap/?lang=zh#physical-constraints)); delegable-work ladder ([Road Ahead](https://grid-robotics-official.github.io/agentic-robotics-roadmap/?lang=zh#road-ahead)).

## 🟡 Your take (open)

**Initial take (Zhenyang, from prompt, 2026-11-15)** 🟢
- The topic is agentic robotics, and this covers some of the major aspects that we need to evaluate.

**Open prompts** (🟡 — mine to provoke, yours to answer):
- [ ] Critical: is S2/S1/S0 just useful vocabulary, or does it predict failure modes you would miss with the older policy/controller split? Which experiment would prove the decomposition is more than taxonomy?
- [ ] Evaluation design: for your roadmap, which dimensions are non-negotiable in the first benchmark: live-world inference, independent verifier, harness attribution, safety/refusal transfer, memory, or workflow responsibility?
- [ ] Creative: what would you build next from here — an "Agentic LIBERO-Pro" that keeps time running and separates call completion from outcome verification, or a workflow benchmark with shared resources and deadlines?
- [ ] Goal-driven: where does your work fit: S2 reasoning/harness, S1 skill/tool interface, S0 control, or the verifier layer? Which layer is currently the bottleneck for robot generalization?
- [ ] Scaling: capped scaling says capability must improve under fixed physical deadlines. How would you measure compute-vs-deadline tradeoffs for PEAR-style long-CoT agents without reducing it to a single score?

## Q&A log
- **2026-11-15 — ingested via `/read-paper` (effort: med).** Source fetched from `https://grid-robotics-official.github.io/agentic-robotics-roadmap/?lang=zh#`; rendered content was English despite the `lang=zh` query. No PDF, arXiv, code, or explicit author list visible in the fetched page; frontmatter uses Grid Robotics as the author and `venue: roadmap`. Deep links use page heading IDs inferred from the visible headings, not independently click-verified. User's roadmap framing recorded under **Your take**.
