# topics/

The **evolving taxonomy**, grouped into a small number of **areas**. One page per topic, named by
its slug (lowercase-kebab); each page declares its `area:` in frontmatter and lists the papers
tagged with it (and how they relate).

## By area

### robotics
- [task-and-motion-planning](task-and-motion-planning.md)
- [motion-planning](motion-planning.md)
- [robotic-manipulation](robotic-manipulation.md)
- [contact-rich-manipulation](contact-rich-manipulation.md)
- [learned-skill-models](learned-skill-models.md)
- [learned-preconditions](learned-preconditions.md)
- [affordances](affordances.md)
- [visual-reasoning](visual-reasoning.md)
- [lifelong-learning](lifelong-learning.md)
- [real-time-control](real-time-control.md)
- [time-efficiency](time-efficiency.md)
- [reinforcement-learning](reinforcement-learning.md)
- [robot-use-agents](robot-use-agents.md)
- [robot-dev-agents](robot-dev-agents.md)
- [agentic-robotics](agentic-robotics.md)
- [humanoid-control](humanoid-control.md)
- [motion-tracking](motion-tracking.md)
- [retargeting](retargeting.md)
- [human-video](human-video.md)
- [in-context-learning](in-context-learning.md)
- [object-flow](object-flow.md)
- [mppi](mppi.md)
- [emg](emg.md)
- [force-sensing](force-sensing.md)
- [tactile-sensing](tactile-sensing.md)
- [tactile-simulation](tactile-simulation.md)
- [compliance-control](compliance-control.md)
- [variable-impedance](variable-impedance.md)
- [feedforward-control](feedforward-control.md)
- [action-chunking](action-chunking.md)
- [non-markovian](non-markovian.md)
- [study](study.md) *(methodology tag — currently robotics-only)*
- [review](review.md) *(methodology tag — viewpoint / agenda essays; currently robotics-only)*
- [structured-exploration](structured-exploration.md)
- [proprioception](proprioception.md)

### language-models
- [llm](llm.md)
- [scaling-laws](scaling-laws.md)
- [fine-tuning](fine-tuning.md)
- [test-time-scaling](test-time-scaling.md)
- [open-ended-discovery](open-ended-discovery.md)

### vision
- [visual-representations](visual-representations.md)
- [multimodal-vision](multimodal-vision.md)

### generative-models
- [diffusion-models](diffusion-models.md)
- [image-editing](image-editing.md)
- [optimal-transport](optimal-transport.md)
- [world-models](world-models.md)
- [video-tokenization](video-tokenization.md)
- [sam](sam.md)

## Conventions
- **Areas are a navigation layer, not folders.** Paper `topics:` frontmatter stays a *flat* list of
  slugs, so one paper can sit in several topics and `rg` still finds everything. The hierarchy lives
  only in each topic page's `area:` field and in the tree above.
- Topic slugs in paper frontmatter must match a filename here.
- `/read-paper` reuses existing slugs and only mints a new topic when genuinely needed; a new topic
  page gets an `area:` (mint a new area only if it truly fits no existing area — currently `robotics`,
  `language-models`, `generative-models`, `vision`).
- `/reorganize` re-derives this grouping and proposes merges/splits as the taxonomy matures.
