---
area: robotics
---

# human-video

Using human video — egocentric, exocentric, in-the-wild internet clips, even generative-video
output — as a data source for robot learning, instead of teleoperation or sim. Core sub-problems:
recognition/reconstruction of the behavior, and [retargeting](retargeting.md) across the embodiment gap.

- [[2026-do-as-i-do-dexterous-manipulation-data]] — reconstructs 4D hand-object interaction from
  monocular RGB and retargets onto a dexterous hand; includes a "filtering playbook" finding only
  ~4–5% of internet clips are usable.
- [[2026-forceband-learning-forceful-manipulation-semg]] — adds the modality video misses: a wrist
  sEMG band measures per-finger contact **force** during demos. Takes the opposite stance to
  Do-as-I-Do (measure force, don't infer it in sim) — see also [emg](emg.md), [force-sensing](force-sensing.md).

- [[2026-zero-wam-in-context-world-action-modeling]] — flips the direction: *generates* human videos
  from action-labeled robot trajectories to build human-robot ICL pairs, then uses human video as a
  test-time task prompt (no retargeting — correspondence at task-semantics level, not motion level).

_A human-data-scaling cluster forming here: Do-as-I-Do and ForceBand disagree on whether contact
force can be recovered from video alone; Zero-WAM sidesteps reconstruction entirely by treating
human video as instruction, not data to retarget._

- [[2026-morphometric-imitation-hand-retargeting-sim-to-real]] *(queued)* — one human HOI demo → contact-aware retargeting → residual RL → zero-shot sim-to-real visuomotor policy across three hands.
