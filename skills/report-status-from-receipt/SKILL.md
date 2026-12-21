---
name: report-status-from-receipt
description: Report execution status strictly from live target read-backs and verified receipts rather than summaries or intent. Use when updating status on any task, script, email, merge, or delegated run.
---

# Report status only from the receipt

## Name the receipt before you report

- Decide what receipt would prove the stage you want to claim, such as a run ID, a read back count, a Sent Items entry, a live hash or a membership count, before you write the status sentence.

- Use the stage the receipt actually proves and no later stage, so a dispatch stays dispatched and a vetting stays vetted until a later receipt moves it forward.

- Report PARTIAL or BLOCKED and name the missing receipt when the proof cannot be obtained, instead of upgrading the status to DONE.

## Keep each status word at its own stage

- Say dispatched only when the brief was sent and the run ID exists, and say started only when that run ID shows running in the registry or gateway status.

- Say vetted and logged only when the review is recorded, and never treat vetted and logged as done, returned or delivered.

- Say done only when a read back from the live destination proves the result, and name the receipt, count or identifier in the same report.

- Say merged only when the branch tip or main hash was read back after the merge, and say sent only when the message was read back from Sent Items.

- Say removed only when the membership or roster count was read back after the removal, and say saved only when the saved file was read back with its contents confirmed.

## Check delegated work before you relay it

- Check the run registry or gateway status for the run ID before you report a delegated run as running, finished or dead, and name the run ID you checked.

- Read the session log before you believe a FAILED label, because a run can finish its work and fail on a later step, and never re-fire blind before you establish what actually landed.

- Report delegated work under the actual agent or worker that produced it, and only after checking the run record.

- Claim a dispatch only after the run ID shows in the gateway or registry, and never claim a run is in flight from a dispatch message alone.

## Correct a status upgrade in the same pass

- Correct a wrong status in the same report that discovers it, naming the earlier wording, the receipt that overturns it and the stage that is actually proven.

- Withdraw a DONE claim in the same pass when a later check shows the work did not land, instead of leaving the earlier claim standing beside the correction.

- Treat the user's live view as governing when it conflicts with an agent-side rendering, and report PARTIAL or BLOCKED instead of defending the agent-side measurement.

## Alternatives for better results

- Report the stage you can prove and name the next receipt you will fetch, when the work is still in flight and the user needs an update now.

- Keep a short status ledger beside a long run, with one line per stage, its receipt and its time, so a later reader can check each claim without re-reading the whole conversation.

- Ask the user for a live screenshot or a read back from their own view when your rendering passes and their view fails, and hold the DONE claim until one view settles the conflict.
