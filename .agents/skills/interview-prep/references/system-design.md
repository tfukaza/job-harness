# System design and whiteboards

## Choose what to teach

Start from the responsibilities and confirmed exercise. Teach the shared concepts required to reason about the system. Use realistic variants to expose decisions. Keep one overview for comparing alternatives. On each focused page explain the mechanism, its benefits and costs, and a concrete example for each side.

Check that related concepts are compared on the right axis. For example, in agent design:

- A chain fixes the sequence of stages. A handoff changes who owns the next decision. Either may include human review.
- A manager delegates a bounded subtask and receives a result. A handoff lets the recipient continue independently. A model or ordinary code can select the recipient.
- Parallelism concerns timing. Independent reads can overlap without multiple agents. A manager may choose to run subtasks sequentially.
- Streaming concerns when updates arrive. A worker pool concerns where tasks run. A lease concerns how long one worker owns an attempt. Avoid implying that each user needs a dedicated process or that every stream needs a queue.

Apply the same test to other domains. Identify which choices can coexist and what would change if one were removed.

## Draw an implementation someone can defend

For an architecture curriculum, introduce a small set of reusable designs after the glossary. Identify them by who owns decisions, work and state. Explain which features can be added to several designs. On each variation, link back to its foundation and show what requirement changes, which component changes and the new failure or cost. Keep familiar visual conventions and omit repeated drawing instructions. Treat these categories as a teaching aid, not a universal taxonomy.

Compare real systems that made different choices. Name the workload, constraints and baseline behind each result. Separate the published design from your own example, then give a measurement that would test the choice on another workload.

For a whiteboard interview, show a plausible implementation for each materially different design. A diagram of stages can explain an algorithm. An architecture diagram should also let the candidate point to where work executes, who owns state and what crosses a process boundary.

- Start with the fewest components that satisfy the requirements. Name actual roles such as client, API, worker, model provider, tool adapter and persistent store. Add a queue, cache or separate deployment only for a stated reason. Logical components may share a process or database.
- Label important arrows with the operation or data exchanged. Make request/response, background work, notifications and retry paths distinguishable. Show where access is checked and writes become durable when those facts affect correctness.
- Explain unfamiliar boxes near the diagram in one short line each. Include a minimal schema when it explains ordering, recovery, authorization or duplicate prevention. Connect fields to behavior and show relationships or uniqueness constraints that enforce the guarantee. Omit full DDL unless requested.
- Put the reason for each design change beside the affected variant. Prefer one legible board per distinct implementation. Reuse the general lesson via a link. Skip repetitive drawing instructions unless explicitly requested.
- Walk a successful request and a failure against the diagram during review. If the explanation depends on a component, edge or stored fact that cannot be found, fix the sketch or explanation.

For example, a customer asking for progress updates can keep a connection to a gateway while a worker runs a task. Show both the live update path and where the completed reply is stored. A message sequence supports replay. A worker lease supports takeover. A stable action ID supports safe retries only within the external service’s guarantees. Explain which mechanism solves each problem.

## Produce the whiteboards

Use the interview’s specified tool when known. Default to actual Excalidraw rendering for system design guides. Keep the boards small enough to reproduce in a timed interview. Use short labels, consistent shapes and colors, visible arrowheads and whitespace. Keep text and connectors editable.

1. Check available tooling and existing local generators. Keep new build inputs and generated files inside the private guide directory. Do not depend on another candidate’s guide or on untracked files being present. Follow harness setup and installation rules.
2. Use the local Excalidraw renderer with its fonts available. A workable browser pipeline uses `convertToExcalidrawElements`, `serializeAsJSON` and `exportToSvg` from `@excalidraw/excalidraw`. Check the installed version against the [element API](https://docs.excalidraw.com/docs/@excalidraw/excalidraw/api/excalidraw-element-skeleton) and [export API](https://docs.excalidraw.com/docs/@excalidraw/excalidraw/api/utils/export) as needed. Never send private material to a hosted editor or rendering service.
3. Render the preview and downloadable `.excalidraw` from the same scene. Embed the SVG with its fonts and the editable scene data in the offline guide. Include a meaningful text alternative, enlargement and a local download. Keep mock solutions inside the answer reveal.
4. Inspect every rendered board for overlaps, cropped text, ambiguous arrows, small labels and missing fonts. Check mobile enlargement. Reopen exported scenes with Excalidraw or its loader, edit a label and verify it survives another save/load. Confirm the downloaded scene matches the preview source.

If the requested renderer is unavailable, explain the limitation and provide the best feasible local sketch. Label any fallback format accurately. Keep diagrams illustrative unless a source documents the specific implementation.
