---
name: resume-style
description: Style rules for writing and polishing resume bullets (action verbs, quantified results, plain language, formatting). Use whenever drafting, tailoring, or editing resume text in the master resume or a job draft.
---

# Resume style

## Credit and scope
Based on the **Harvard College Guide to Creating a Strong Resume**, Harvard Faculty of Arts & Sciences,
Mignone Center for Career Success: https://careerservices.fas.harvard.edu/resources/create-a-strong-resume/
This is a paraphrased summary for personal use, not Harvard's text, and Harvard has not endorsed this repo.
Read the original for the full guidance, templates and sample resume. Items marked **(harness addition)**
are not from Harvard; they are this repo's own conventions.

## Language should be
- Specific rather than general.
- Active rather than passive ("Led X", not "X was led").
- Written to express, not impress; plain and articulate, not flowery.
- Fact-based: quantify (numbers, scale, time, percentages) and qualify (what changed, for whom).
- Easy to scan quickly, for both people and applicant-tracking systems.

## Top mistakes to avoid
1. Spelling and grammar errors.
2. Missing email or phone.
3. Passive language instead of action verbs.
4. Poor organization; not concise or skimmable.
5. Not showing results.

## Don't
- Use personal pronouns (I, we), narrative style, slang, or colloquialisms.
- Abbreviate (spell things out; widely known industry terms like "API" or "SQL" are fine, **harness addition**).
- Include a picture, age, gender, or references.
- Start each line with a date.

## Do
- Be consistent in format and content (spacing, bold, italics, capitalization).
- Keep it easy to read, balancing white space.
- Order headings by importance; within each, list items most recent first.
- Avoid unexplained gaps in dates.
- Check the layout survives conversion to PDF.
- Tailor to the type of position; show the skills the employer values.

## Action verbs
Start every bullet with a strong past-tense verb (present tense for current work). Harvard groups verbs by
theme; ones that suit engineering work (see the page for the full lists):
- Leadership: Led, Spearheaded, Orchestrated, Coordinated, Directed, Oversaw, Improved, Increased, Surpassed
- Technical: Built, Designed, Engineered, Optimized, Programmed, Streamlined, Standardized, Maintained, Upgraded, Overhauled, Solved
- Research: Investigated, Identified, Tested, Evaluated, Modeled, Diagnosed, Determined
- Organizational: Implemented, Launched, Generated, Reduced, Simplified, Expanded, Monitored, Validated, Verified
- Creative: Created, Established, Founded, Initiated, Integrated, Introduced, Invented, Redesigned
- Communication: Documented, Presented, Collaborated, Authored, Negotiated

## Using AI
Harvard's guidance: use AI to brainstorm, tighten, or add job-description keywords, but the person must
remain the author and the result must authentically represent them (AI alone tends to be generic).

## Harness rules layered on top **(harness addition)**
- **Never add facts.** Style edits may reword; they may not add employers, titles, dates, tools, or numbers
  that are not in `main/main.yaml` (see AGENTS.md).
- **One bullet = verb + what you did + result/scale**, one to two lines. Lead with the result when it is the strongest part.
- **Give the first bullet context and an achievement.** For each role or project, use the first bullet to
  explain what the main project, product, or responsibility was and what you accomplished. A short phrase
  about what it did or who used it should give readers enough context to understand the bullets that follow.
  A one-bullet entry still needs both. Keep bullets about the same initiative together, and introduce a
  second initiative before describing its implementation. Lead with the work most relevant to the role.
- **Write for a recruiter with no technical or domain background.** Use everyday language to explain what
  the work accomplished. Keep useful technical terms and pair them with a concrete result, finding, or
  metric the reader can understand. “Cut operating costs by 10% by optimizing Kubernetes deployments”
  pairs the mechanism with a clear outcome. When there is no measured result, explain what the work
  let a person do or what it helped them learn.
- **Use relevant technical terms sparingly.** Read the posting for a few terms that clarify the work already
  supported by the source. For example, "evaluated agent conversations across steps" can become "ran multi-turn
  evals." Tie each term to a concrete action or outcome and skip filler
  adjectives, keyword strings, and terms that imply extra scope or a tool the candidate did not use.
- **Give benchmarks a baseline and scope.** Use figures supported by `main/main.yaml` or a cited
  source. State what was measured, what it was compared with, and the relevant conditions, such as
  startup or a single task on the same model. Include correctness when it makes the comparison
  meaningful. If the baseline or workload is unknown, use a documented achievement instead.
- **Proofread the summary and opening bullets on their own.** They should tell a recruiter what each
  entry is about and why it matters. Use the summary for relevant evidence such as adoption, a
  shipped capability, or a measured result. Give each following bullet a distinct contribution.
  Read the full resume in order and trim repeated phrases, project descriptions, and overlapping
  claims. Keep supporting bullets together so the reader can follow each initiative.
- Prefer 3-5 bullets for the most relevant role, 1-3 for older or less relevant ones. Aim for one page.
- Visual layout (page fill, bold keywords, spacing, skills groups) is the `resume-layout` skill; the template and
  `hj build` own fonts and spacing, so never adjust those by hand.
