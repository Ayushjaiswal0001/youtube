# X100 production operations guide

Reviewed 2026-11-29 for the Natkhat Toons closeout. Repository: Ayushjaiswal0001/youtube at D:\X100-youtube. Fresh main before this closeout was `d11233942573cf2d652f781377e7d87f336c9b0a`. This update is Natkhat-only; Academic Biohacker and Nexus Node remain outside this assignment. The owner authorized normal scheduled Natkhat publishing through the existing gates; no manual dispatch or immediate public upload is authorized.

## Current workflow state

Read-only GitHub checks found:

- academic-biohacker daily: disabled_manually
- natkhat-toons daily: active, workflow ID 425309829; `29 10 * * *` UTC
- nexus-node daily: disabled_manually
- production (manual): active, idle
- produce, CI, security: active
- Actions runs in progress: none

The disabled-schedule dates and pause-access note in this older multi-channel snapshot are historical. The Natkhat workflow, run history, and production state are refreshed in the Natkhat-only section below.

The Natkhat row above supersedes its 2026-11-26 snapshot. Other channel status lines are retained as historical context and were not re-audited for this Natkhat-only task.

### Natkhat incident and readiness snapshot — 2026-11-29

- The latest Natkhat run is scheduled run `46175238901`, created 2026-11-28 at 18:19 UTC (`23:49 IST`) on SHA `6c9be1f95166df87220cac879aa68b9fa9fe8f12`; conclusion: failure. The Short failed its publishing gate because required characters were cropped (23/24 checks passed). The Long render and gate passed (25/25), but the delayed start missed the release window, so no upload was attempted.
- There is no Nov 29 Natkhat run record as of this snapshot. The next nominal trigger is Nov 30 at 15:59 IST; intended YouTube release remains 18:00 IST. Do not substitute a manual dispatch.
- Current main contains the camera-aware motion fix from PR #34. A no-upload render of Short `natkhat-haveli-e4` from current code passed 24/24 technical checks at 1080×1920, 30 fps, 31.67 seconds, with zero required-subject crop frames. Gappu is deliberately excluded during Chiku's close-up; the QC report records that as a warning, not a required-subject failure.
- A no-upload Long render of `natkhat-haveli-stage-e1` passed 27/27 technical checks at 1920×1080, 30 fps, H.264/AAC and 98.22 seconds. It had 18 directed shots with zero violations, no required-subject crops or subtitle collisions, and passing audio/video sync and level checks. The contact sheet was visually inspected; pronunciation has not had human review. This local preview is not upload or schedule evidence.
- The Natkhat-only bank now contains six Short plans and six distinct 16:9 plans. The six Long plans each have 18 scenes, valid character poses, and conversation shot plans with zero continuity warnings. The selected Short and Long plan IDs in isolated availability checks are `natkhat-haveli-e4` and `natkhat-haveli-stage-e1`.
- No new YouTube video ID, stored `publishAt`, or upload-ledger record is claimed from the failed Nov 28 run. Automated scheduled acceptance remains pending.

## Read-only preflight

Use these commands from the X100 checkout. Do not pass secrets or print environment values.

    gh workflow list --all --repo Ayushjaiswal0001/youtube
    python -c "from factory.controls import pause_state; print(pause_state().as_dict())"
    python -m factory.cli plan available --channel all --format shorts
    python -m factory.cli plan available --channel all --format long
    python -m factory.cli publishing --channel all --json
    python -m factory.cli ops --channel all --json

Plan availability is no-render and no-upload. Publishing and ops report local policy/ledger state; they do not prove live YouTube metadata. A fresh activation preflight must verify channel identity and pending releases through an approved non-secret status operation.

## Schedule and expected release windows

Cron is UTC. The scheduled workflow starts each channel two hours before its configured release and creates independent Short and horizontal jobs.

| Daily workflow | Cron UTC | Nominal start IST | Nominal release IST | Formats |
| --- | --- | --- | --- | --- |
| nexus-node daily | 30 12 * * * | 18:00 | 20:00 | Short and horizontal |
| academic-biohacker daily | 30 4 * * * | 10:00 | 12:00 | Short and horizontal |
| natkhat-toons daily | 29 10 * * * | 15:59 | 18:00 | Short and horizontal |

These are configured times, not proof that a run occurred or YouTube stored publishAt. The channel JSON policies use scheduled mode, scheduled_upload=true, late policy shift, 90-minute grace, 15-minute minimum lead, and allow_public_upload=false. Natkhat is forced madeForKids=true.

## Rendering and publishing gates

The production path checks pause and content availability, takes the channel/plan JobLock before modifying the journal, renders and validates, writes a manifest, and applies the publishing gate. Upload requires explicit workflow and channel policy authorization, matching channel identity, and a passing gate. Scheduling additionally requires the schedule guard and YouTube status read-back. Missing, mismatched, or unreadable publishAt must fail closed. A computed release time or private upload without matching read-back is not scheduled-release success.

Production concurrency is grouped by channel and format and does not cancel the active job. A Short and horizontal job can proceed separately. GitHub concurrency has one running and one pending slot per group; it is not a durable unbounded FIFO.

## Safe owner activation sequence

Do not activate until PR #23 is independently reviewed and merged, final PR CI/security and main CI pass, and a fresh owner-controlled account preflight passes. The initial CLI push failed because an injected token had read-only repository permission; the existing authorized keyring identity published the branch. Review the corrected Academic and Nexus derivatives under `audit-artifacts/corrected-2026-11-26/build/academic-biohacker/academic-post-meal-walk/` and `audit-artifacts/corrected-2026-11-26/build/nexus-node/nexus-data-wall/` before either is release-eligible; the preserved originals contain stale copy. Then follow X100_FINAL_ACTIVATION_HANDOVER.md. Nexus is first; activate one channel only, verify actual YouTube metadata, and consider the next channel only after that evidence.

After the owner has approved Nexus, the exact enable command is:

    gh workflow enable "nexus-node daily" --repo Ayushjaiswal0001/youtube

To disable it:

    gh workflow disable "nexus-node daily" --repo Ayushjaiswal0001/youtube

These commands are listed for owner use only. Neither was executed in this audit.

## Pause, resume, and emergency stop

The supported global stop command is:

    python -m factory.cli pause

Global resume:

    python -m factory.cli pause --resume

Channel-scoped stop/resume:

    python -m factory.cli pause --channel nexus-node
    python -m factory.cli pause --channel nexus-node --resume

During an incident, disable the relevant scheduled workflow and apply the global pause in the runtime whose state directory the workflow actually reads. Cancel an in-progress Actions job if necessary. Workflow disable and pause do not remove a publishAt already stored by YouTube. Inspect YouTube Studio and use owner-approved controls for an already scheduled video. Do not change OAuth scopes or credentials.

## Failure and recovery procedure

1. Inspect the exact workflow run, job, and failed step.
2. Determine channel, plan, format, whether rendering or upload began, and whether YouTube returned a video ID.
3. Inspect sanitized qc.json, publish_gate.json, manifest.json, job.json, and runs.jsonl as appropriate. Do not read or print OAuth values.
4. Confirm no competing writer. JobLock uses an OS lock; do not manually delete .guard files or force stale metadata.
5. Resume interrupted rendering only after confirming plan/journal state and a clear owner. An already published plan must not be regenerated for upload without explicit duplicate review.
6. If a private upload lacks a verified schedule, leave it private, stop retries, and hand it to the account owner. Do not claim release success.

## Current content capacity

Natkhat's authored bank now contains six unused Shorts across Haveli and Jungle and six unique horizontal stories. Each Natkhat Long plan has 18 scenes and 192–213 Hindi words, and all six produce a zero-warning directed shot plan. The cache-backed next Short remains e4; the Long selector starts with `natkhat-haveli-stage-e1`. Availability and authoring tests use isolated temporary state and do not prove YouTube publication.
