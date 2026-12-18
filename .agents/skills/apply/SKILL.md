---
name: apply
description: Build the approved resume PDF and open the application portal with the form pre-filled and resume attached, then hand off to the user to submit. Use after the user approves a draft.
---

# Apply

Before preparing an application, repeat the [company and preference check](../find-jobs/SKILL.md#before-shortlisting-companies)
for this employer, including direct links and previously approved drafts. Stop if the company or role is excluded.

In review mode, explicit approval in chat counts for the draft or set of drafts the user reviewed.
Record it with `uv run hj approve jobs/<slug>` for each approved draft. This leaves `draft.yaml` as-is
and records approval for the current version. A draft edit requires new approval. A user-set
`approved: true` also works. If the user hasn't approved the draft, stop at the preview.

1. `uv run hj build jobs/<slug>` writes `Company - Role - Month Year - Resume.pdf` using the job's intake month.
   Share the PDF path printed by the command and ask the user to open and check it. Wait for confirmation.
   Attach that same named PDF to the application and use its path in the tracker.
1b. `uv run hj form jobs/<slug> <url>`, then write `answers.yaml`: facts from `profile.yaml`, free-text questions
   with the `write-answers` skill, then the `review-answers` panel. Show the user the answers with the panel's
   findings (review mode: the user decides).
2. Get the application URL from `job.md`. With `browser: agent` (default in `main/mode.yaml`): `uv run hj plan` and
   the `fill-in-browser` skill (your own browser/computer-use tool, the user's browser). Otherwise the Playwright path: Run `uv run hj apply jobs/<slug> <url>` (interactive; it fills fields, attaches the PDF, then pauses).
3. **Never click Submit.** The user reviews every answer and submits themselves.
4. After the user confirms they submitted, run `uv run hj track add "<company>" "<role>" --url <url> --resume "<named PDF path>"`.
5. Don't log an application the user didn't confirm submitting.
