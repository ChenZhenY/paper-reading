# topics/

The **evolving taxonomy**, grouped into a small number of **areas**. One page per topic, named by
its slug (lowercase-kebab); each page declares its `area:` in frontmatter and lists the papers
tagged with it (and how they relate).

## By area

### robotics
- [task-and-motion-planning](task-and-motion-planning.md)
- [robotic-manipulation](robotic-manipulation.md)
- [contact-rich-manipulation](contact-rich-manipulation.md)
- [learned-skill-models](learned-skill-models.md)
- [learned-preconditions](learned-preconditions.md)
- [affordances](affordances.md)
- [visual-reasoning](visual-reasoning.md)
- [lifelong-learning](lifelong-learning.md)

### language-models
- [llm](llm.md)
- [scaling-laws](scaling-laws.md)
- [fine-tuning](fine-tuning.md)

## Conventions
- **Areas are a navigation layer, not folders.** Paper `topics:` frontmatter stays a *flat* list of
  slugs, so one paper can sit in several topics and `rg` still finds everything. The hierarchy lives
  only in each topic page's `area:` field and in the tree above.
- Topic slugs in paper frontmatter must match a filename here.
- `/read-paper` reuses existing slugs and only mints a new topic when genuinely needed; a new topic
  page gets an `area:` (mint a new area only if it truly fits neither `robotics` nor
  `language-models`).
- `/reorganize` re-derives this grouping and proposes merges/splits as the taxonomy matures.
