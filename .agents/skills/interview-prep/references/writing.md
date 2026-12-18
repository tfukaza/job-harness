# Writing and delivery

## Organize for recall

Assume an experienced engineer unless the user indicates otherwise. Use a compact glossary when shared vocabulary matters. Explain the first unfamiliar term in place. If the same term has two meanings, distinguish them before either is used heavily.

Map each idea to one home. Introduce reusable mechanisms before specialized applications. For example, a worker pool can serve many customers, a lease allows recovery of abandoned work, and streaming controls when output is visible. A worker is also sometimes the name of a specialist agent. Explain those distinctions once, then link to them where relevant.

For a broad guide, use a short overview with the key decisions and links to focused subpages. Group related choices by the question they answer. Put selection advice in the overview. Avoid repeating it in introductions, summary boxes and closing paragraphs on every page. A short answer can skip this structure entirely.

## Explain a concept

1. **What it is.** Name the idea and define it independently of the example. Give the reader a reason to care.
2. **How it works.** Use a diagram if it teaches something useful. Put one step per visible row. Explain the reason for each important component or decision.
3. **Pros and cons.** Give a general benefit and cost, including the conditions under which each holds. Pair each with a brief concrete example. Use the same scenario for both sides when that makes comparison easier.

For example, independent calls can overlap when capacity is available. Two reads taking 300 and 400 ms can finish in roughly 400 ms together. The cost is higher simultaneous demand. With one available slot, the second read waits. Treat the numbers as illustrative.

Introduce an example's goal before showing its inputs. Vary examples across topics. Reserve long worked scenarios for applied practice. When explaining alternatives, change one requirement at a time so the reader can see why the design changes.

## Cut before shipping

- **Preserve the reasoning.** Cut repeated framing first. Keep the mechanism's name, what it consumes and produces, why it works and where it fails. If a short overview would erase the engineering, link it to a focused subpage. Match the breadth requested even when it goes beyond the interview format.
- **Check for lost distinctions.** For example, “validate the call” can hide schema checks, caller authorization, business policy, confirmation and a final conditional write. “Words and meaning” can hide BM25, embedding similarity, rank fusion and reranking. Explain the relevant steps and why each exists. Use the same test for unfamiliar topics.
- **Swap the example.** If changing industries breaks the definition or trade-off, rewrite the principle. If a hypothetical prompt dominates the curriculum, redistribute attention using the real interview evidence.
- **Follow the dependencies.** Can someone understand this page without guessing which concept was introduced elsewhere? Move shared prerequisites earlier and cross-link them.
- **Read it aloud.** Remove duplicate framing, ornamental labels, generic advice and unexplained shorthand. Keep qualifications that affect a decision. Move code, formulas and transport detail behind optional disclosures unless they are being assessed.
- **Test transfer.** Include a follow-up with a changed constraint. Check whether the material supports reasoning through it without memorizing the example.

## Full guides

Use readable typography, descriptive page titles, regular document sections and a navigation hierarchy. For longer guides give each subpage a stable direct link, visible current location and compact mobile navigation. Preserve deep links when reorganizing. Prefer stable topic identifiers shared by content, diagrams and navigation so a chapter reorder cannot silently shift the figures.

Keep explanations and static steps visible. Use controls for meaningful changes, such as exploring a bottleneck or practicing a timed round. Hide mock answers and example whiteboards until revealed. If time is short, provide a prioritized route with durations that fit the budget.

Embed the resources needed to study offline. Avoid runtime network requests, external scripts and local servers. Label optional online sources. Escape private or external text as data. Exclude meeting credentials, raw emails and sensitive identifiers.

Open the delivered HTML from disk with networking disabled. Check desktop and phone widths, direct links, back/forward, navigation, long labels, readability, overflow and console errors. Check each lesson against its diagram and controls. Exercise all study routes, timers, answer reveals and downloads that exist. Verify page counts and time totals after changes. Inspect actual rendered pages. Report any limits on testing.
