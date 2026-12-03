---
name: write-answers
description: Write free-text application answers using specific examples of the user's own writing to match their voice in a professional register. Ground the content in the user's facts and company research. Use whenever answers.yaml has a textarea or open question.
---

# Write answers in the user's voice

You write the whole answer; the goal is that it reads as written by the user, not by an AI.

## Voice setup (once, then reuse)
- `main/voice.md` is the user's voice card (register, rhythm, words they use, a never-use list, exemplars).
- Missing or stale? `uv run hj voice collect` (gathers, locally only: messages the user typed to coding agents,
  their own pre-AI repo prose and commits, resume bullets -> `main/voice/samples.md`; sources in `main/voice.yaml`).
  Then have a strong-model subagent distill `samples.md` into `main/voice.md` and show it to the user once.
- Samples and the card are personal data: never commit, quote or send them anywhere outside this machine.

## Cite specific writing samples for each answer

- Pick two or three user-authored sentences or short passages before drafting. Prefer writing that does similar
  work to the answer, such as an essay paragraph that explains a tradeoff or a message that describes how a
  project worked. Use a draft or notes the user wrote for this question when available, alongside a comparable
  passage from their essays, original messages, or the numbered examples in `main/voice.md`. Check authorship
  before relying on collaborative drafts, and skip AI-written passages.
- Record the source and the feature to carry over in the local `answers-review.md` under the question. Use
  locators a reviewer can find, such as a file and section, a numbered exemplar, or a dated user message and
  its topic. For instance, cite a passage for its sentence rhythm or the way it connects a decision to its
  reason. Keep these citations out of the answer sent to the employer.
- Revise wording against those passages. Match the user's clause order, choice of connectors, and way of
  introducing an example when they fit the question. Set the register from section 0 of the voice card.
  Clean up filler, slang, and grammar for a hiring audience while keeping the user's reasoning intact.

## Answer the question (the most important rule)
An answer is not a resume summary. Work out what the question is really asking, answer **that** in the first
sentence, and use the user's experience only as evidence for the answer (at most about a third of the words).
Test: could this text be pasted under a different question unchanged? Then it does not answer this one.
Tone: interested, not enthusiastic (voice card section 0). Lead with the most interesting specific (an opinion,
the problem itself, a tradeoff) so the answer is worth reading. Interest is about the work, never about metrics,
benchmarks, funding or prestige. Then run the `review-answers` panel before the answer is used.

What each common question is really asking:
- **Why this company / why are you interested?** What about *this company* draws the user: its product, its
  technical bet, how it works, what it publishes (from research.md), connected to what the user already chooses
  to work on. Their experience proves the interest is real; it is not the answer.
- **Why this role / what would you work on?** What the role's work is, and why that work fits what the user wants
  to do next.
- **Tell us about a project / something you built.** One project, told as: the problem, what the user did, a
  decision or tradeoff they made, the result. Not a list of projects.
- **A challenge / failure / disagreement.** One specific situation, what the user did, what they learned or would
  do differently. Must come from a real item; if main.yaml has no such story, stop and ask the user.
- **What are you looking for / goals?** What the user wants next, from their stated preferences.
- **Anything else we should know?** One useful thing not already on the resume, or skip if optional.
Motives and preferences are facts too: take them from `main/motivations.md` first (the user's own words), then
`search/preferences.yaml` notes and feedback reasons; never invent feelings, opinions or lessons learned. If the
real motive is unknown: in review and assist modes ask the user and add their answer to `main/motivations.md`;
in yolo mode use only what is recorded, or stop.

Before writing: if research.md quotes a company policy restricting AI-written applications, do not draft.
Ask the user for their own draft and only refine it (clarity, flow, concision), keeping their content.

## Per question
1. Read the question (and any word/character limit), `research.md`, `job.md`, `draft.yaml`, `main/main.yaml`,
   `main/profile.yaml`, `main/motivations.md`, and `main/voice.md`.
2. Decide the answer first (see above), then pick evidence: 1-2 true things the user did (main.yaml ids) and the
   specific company facts (research.md) that support it. One real company fact beats three generic ones.
   No invented motives, history, feelings or numbers.
3. Write and revise against the cited samples at the register set by the voice card's section 0. Use first
   person, plain words, and the user's sentence length and connectors. Default
   60-120 words unless the form says otherwise. No greeting, no sign-off, no restating the question.
4. Self-check, rewrite until all pass:
   - the first sentence answers the question; experience is supporting evidence, not the bulk
   - nothing from the never-use list; no sentence that would fit any other company
   - every claim traces to main.yaml / profile.yaml / research.md
   - read it next to the cited passages and check which wording or sentence structure reflects them
5. In `answers.yaml` record `source:` (main ids + research.md) and `voice: main/voice.md`.

Yes/no, dropdowns, and factual fields are not this skill: answer those from `profile.yaml` (see `apply`).
