---
name: manage-delegated-run-lifecycle
description: Track delegated background runs from receipt through verified live read-back without re-firing unknown states. Use when launching, checkpointing, monitoring, or halting async agent jobs.
---

# Manage the Delegated Run Lifecycle

## Preflight and attribute the launch

- List every file, payload and input the brief depends on before you fire, and read each one back from the exact path and machine the receiving run will read it from.

- Treat a file that exists only in your own workspace as not staged, and stage it and verify it again before launch rather than naming it in the brief and assuming it travels.

- Verify the completeness of every staged pack before firing, checking its expected item count, length or end marker so a truncated pack is treated as not staged.

- Check the brief is self contained, with the goal, the inputs, the stop conditions and the expected output named, so the run never has to guess at material held in another chat.

- Hold the launch and report BLOCKED when any staged input cannot be read back or is incomplete, naming the missing item instead of firing and letting the run no-op.

- Probe the route, not just the session, when a leg depends on a capability of a pass through or API route, and run one cheap probe call proving that capability exists on that route before firing the full leg.

- Verify the target session or machine actually carries every tool the brief requires before you fire, and prefer a session already proven to carry the tool over a fresh session when the tool set varies between sessions.

- Re-fire through a proven session when a run reports a required tool is missing, and record that the brief was not the problem.

- Confirm any watcher, waiter or heartbeat set for the run is alive with a test signal or a recent tick before you rely on it, because a watcher that dies silently proves nothing about the run it watched.

- Name the watcher interval in the launch record, so a later reader knows how long silence must last before it means anything.

- Extract and verify any key, credential reference or access path that follow on work will need before you retire the machine, account or route that holds it, and confirm the surviving route can reach it before the retirement completes.

- Never write a secret value into a brief, a log or this skill while preserving access, and name the blocked follow on work plainly when the value can only come from the user.

- Report the run ID to the user and to the owning workstream at the moment you fire, in the same message that announces the launch.

- Log the run ID beside the workstream, the brief name and the machine it runs on, so any later run list can be reconciled against your own launches first.

- Check your own agents and workstreams before reporting a run as unknown, and attribute it in the follow up report when the log names it.

- Report DONE, PARTIAL or BLOCKED for the launch itself, separate from the run result, with the staging checks passed, the session capability verified and the run ID.

## Checkpoint and commit during the run

- Estimate the item count and the time per item before starting any batch that could run longer than about ten minutes or touch more than about twenty items.

- Split the work into batches small enough to finish and verify well inside the run limit, such as twenty to twenty five items at a time.

- Write a progress ledger before the first batch starts, naming each batch, its items, its status and where its output will be committed.

- Apply or save each finished batch to its real destination before starting the next batch, instead of holding all results in memory, in a tab or in a single end of run write.

- Verify the committed batch landed by reading back a count or a sample from the destination, and mark that batch done in the ledger only after the read back passes.

- Record partial failures inside a batch in the ledger with the item and the error, then move on to the next batch rather than letting one item stall the whole run.

- Read the progress ledger first when a run times out, is capped or is continued by another worker, and skip every batch already marked done and verified.

- Report DONE, PARTIAL or BLOCKED from the ledger counts, naming how many items are committed and verified, how many remain and what the next batch is.

- Stop and surface the blocker when the destination cannot be written incrementally, rather than running the whole batch on the hope that the final write will survive.

## Sequence and monitor off the run registry

- Sequence a chain off the authoritative run registry or gateway status for its own run IDs, never off completion notices, status reports or a rendered board, because notices lag the registry and a successor sequenced off them can sit unfired while its worker idles.

- Fire the successor leg in the same pass that the registry first shows its predecessor in a terminal state, and verify the successor run ID exists in the registry before reporting the chain as continuing.

- Record each leg state distinctly as queued, fired and running, terminal, or awaiting an approval gate, and never collapse queued or awaiting approval into stalled.

- Apply a stall test only to a leg that has actually fired, using that leg's own current log or registry entry, and repoint any state file that still names a finished leg before reading a stall verdict from it.

- Check for a pending user approval gate before diagnosing any pause as a stall, and report an approval wait as an approval wait, naming what approval is owed.

- Sweep your own in flight runs on the watcher cadence against the registry, so a run that died seconds after firing is detected and re-fired or reported within one interval instead of sitting dead for hours.

- Treat an idle worker whose predecessor is terminal in the registry as a sequencing defect owned by the orchestrator, and surface it as such rather than as a capacity fact.

## Halt and prove it cannot revive

- List every layer that can restart the work before you kill anything, covering the scheduled job and any live occurrence, watcher and heartbeat jobs, server side queues, chain masters and waiters, detached parent scripts, and launches made from another machine.

- Read the job definition, the queue state and the process tree on every machine the run touches, because a leg launched from one machine is invisible to a kill pass on another.

- Check a machine with no shell reach through its gateway status and result calls instead of process lists, such as a remote host without shell access.

- Record the longest watcher or heartbeat interval in the list, because that interval sets how long the proof of the halt has to last.

- Remove or disable the scheduled job itself and verify it is absent from the job list, rather than only cancelling the current run, because a live occurrence can keep writing launchers.

- Kill parent scripts before their children, because detached children survive a parent kill and keep running under a new parent.

- Drain or clear queued entries at the gateway or server explicitly, because cancelling a running entry does not stop a queued entry from firing later.

- Stop watcher and heartbeat jobs that relaunch the work, and confirm no waiter is left waiting on a result that will never arrive.

- Recheck every layer after killing, reading process lists, job lists, queue state and the logs of the waiters and workers themselves rather than only a master log.

- Wait longer than the longest watcher or heartbeat interval and recheck again, because a watcher that only fires every ten minutes can revive a run that looked dead at minute two.

- Confirm that no new output files, completions or spend appear during the quiet window, and tally what already landed on disk separately from what never ran.

- Report the halt layer by layer, naming each layer checked, what was killed or removed, and what the quiet window recheck showed.

- Say PARTIAL or still reviving instead of fully halted when any layer cannot be checked, and name the unchecked layer as the blocker.

- Correct a halt report promptly when a later check finds a revival, stating which layer revived it and what was done next.

## Alternatives for better results

- Run one small proven launch through the full preflight first when a new workstream or machine is untested, so staging and tool gaps surface on a cheap run instead of the main one.

- Shorten the first batch when the time per item is unknown, measure it, and size the remaining batches from that measured rate.

- Prefer removing the job over disabling it when the user has ended the work for good, because a disabled job is easier for a crossed edit to re-enable later.

- Keep a short halt ledger while you work through the layers, so a run that times out mid halt can be resumed from the layers already proven dead.
