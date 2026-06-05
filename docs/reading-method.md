# How to read a paper — the method this repo follows

The reading skills (`/read-paper`, and the planned `/go-deeper`) follow this method. It's
distilled from proven advice, with attribution so you can go to the source. Pair it with
[`research-stance.md`](research-stance.md), which governs *how the AI thinks* while doing it.

## The three passes (Karpathy, adapted for reading *with* an AI)

Karpathy's habit for reading anything with an LLM: *"pass 1 is manual, then pass 2
'explain/summarize', pass 3 Q&A … I usually end up with a better/deeper understanding than if
I moved on."*

- **Pass 1 — manual, by _you_.** Title, abstract, figures, conclusions. Form your own first
  impression *before* the AI frames it. This pass is deliberately not delegated — it's where
  your independent judgment starts (see the stance doc on protecting the generative act).
- **Pass 2 — explain / summarize.** The AI distills: the one-sentence contribution, *Key
  insights*, *Implementation & results*. This is what `/read-paper` produces.
- **Pass 3 — Q&A.** You and the AI interrogate the paper (`/go-deeper`). Detail is pulled on
  demand, not transcribed up front.

## Read critically (Mitzenmacher)

*"Reading a research paper must be a critical process … be suspicious."* Don't assume the
authors are right. Ask:
- Are they solving the **right problem**? Is there a **simpler solution** they ignored?
- What are the **limitations** — *including ones the authors don't admit*?
- Are the **assumptions** reasonable? Is the **logic** sound, or is there a flaw?
- If there's data: did they gather the **right data, the right way**, and **interpret it
  reasonably**? Would **other data** be more compelling?

## Read creatively (Mitzenmacher)

*"It is always easier to tear something down than to build it up."* The creative read is
harder and worth more. Ask:
- What are the genuinely **good ideas**? Do they have **applications/extensions** the authors
  missed? Can they **generalize** further? What **improvement** would matter in practice?
- The key prompt: **"If you were going to start doing research from this paper, what would be
  the next thing you would do?"**

## Name the contribution in one sentence (Mitzenmacher)

Good papers answer a **specific question**. State the question and the paper's answer in one
sentence — if you can, you've found the contribution. Then outline the 3–4 most important
subpoints. This sentence leads *Key insights*.

## Compare to other work (Mitzenmacher)

Merit is relative. Are the ideas **novel**, or have they appeared before? Classify the
contribution — most papers are one of:
- a **new idea**,
- an **implementation** that shows an idea works, or
- a **unification** bringing prior ideas under one framework.

This drives *How this relates to what I've read* (compared against the database).

## Taste lenses for ML method papers

- **The Bitter Lesson (Sutton):** does the method **scale with compute and data**, or does it
  lean on hand-engineered human knowledge that more general methods will eventually beat? Be
  wary of cleverness that won't scale.
- **Importance ≠ difficulty (Nielsen):** is the result **important**, or merely **hard**? Say
  which.

## Division of labor

The AI does passes 2–3, generates the critical/creative **questions**, and the comparison.
**You** do pass 1 and supply the **answers** — your opinion, your "what I'd do next", your
importance call. The AI never answers the critical/creative prompts for you; that read is what
actually builds understanding.

---
Sources: M. Mitzenmacher, *How to Read a Research Paper*; A. Karpathy on LLM-assisted reading;
R. Sutton, *The Bitter Lesson*; M. Nielsen, *Principles of Effective Research*.
