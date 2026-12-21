---
name: verify-email-message-completeness
description: Read back staged or sent emails directly from the mailbox (recipients, CC, subject, body, attachment names and count) before reporting complete. Use when drafting, editing, or sending email via agents or APIs.
---

# Verify Email Message Completeness

## Build the completeness checklist before acting

- Write down the expected state of the message before you send it or edit it, covering subject, recipients, BCC recipients, body elements and every attachment by file name.

- Confirm the exact attachment field shape the sending route expects before you compose the send, because a malformed attachment field can be accepted silently and the attachment dropped without an error.

- Use the upload flow the route requires when it needs an uploaded file reference, and keep the file name, mimetype and returned reference together until the send is verified.

- Snapshot every field of each draft before a bulk edit, not only the body text you plan to change.

## Prove the mailbox can send before relying on it

- Treat read access and draft creation as proof only of read and draft rights, because a mailbox can accept a fully verified draft and still deny the send itself.

- Probe the send permission for a shared, alias or role mailbox before the first consequential send from it, and name the exact right that is missing when the probe returns a permission denial.

- Stop at the verified draft when sending is denied, and report the unblock options plainly, such as the user tapping send in that mailbox or a grant of the send right, instead of quietly sending from a different mailbox and breaking the from address the task required.

- Check any scheduled or recurring send that will use the same mailbox against the same permission result, so the job is not left to hit the identical denial on its next fire.

## Verify a send on the route that exposes the fields

- Some mail APIs silently accept a misnamed recipient or CC field and drop it without returning an error; only a live read-back catches it.

- On a mail route, read back the sent message from the sending mailbox after the service accepts the send, and treat that read-back as the only proof of what was sent.

- On that route, check the read-back against the checklist item by item where the route exposes the field, confirming the subject, the recipients, any BCC copies that should exist and each attachment present by name.

- Report the send as done only when the read-back matches the checklist, and name the missing element instead when it does not.

## Prove delivery beyond the sent copy

- Treat a copy in Sent Items as proof that a send was accepted, never as proof that the message arrived, because a recipient server can bounce the message seconds later.

- Watch for a bounce or non-delivery report after a consequential send, and reclassify the send as not delivered the moment one lands, naming the gate the bounce describes.

- Count delivery as proven only when the recipient side confirms it, such as a reply on the thread, a recipient acknowledgment, or a served change the message asked for.

- Resend through the channel that is proven to reach the recipient when the first address bounces, and say plainly that the earlier package was likely never delivered instead of assuming it arrived.

- Keep staged, sent and delivered as three separate states in every report, because a verified unsent draft, an accepted send and a confirmed delivery are different outcomes.

## Verify message state from the authoritative folder

- Read Sent Items before characterizing a message as sent, unsent or deleted, because draft state and inventory notes can diverge from the sent record.

- Correct the record in the same thread when the sent copy reverses an earlier state claim, and state which check misled the first reading.

- Report a draft the user still has to push as staged and unsent, even when its content is fully verified, and never fold it into a sent count.

## Respect limited mail connector capabilities

- On a limited mail connector route, verify only what that connector returns, and inspect its documented list, search and read capabilities before making claims.

- Do not claim BCC, attachment names or draft fields were verified through a connector that does not expose those fields, unless the connector actually exposes them.

- On a limited connector route, look up Sent Items with the same account only when the user asks for verification or the result is incomplete or uncertain, and state the unverified fields plainly when a check cannot be completed there.

- Do not use a connector without draft operations for a bulk draft edit, and use a route that exposes the draft fields for that work instead.

## Verify bulk draft edits field by field

- Re-read every edited draft after the edit lands on a route that exposes draft fields, and compare all of its fields against the pre-edit snapshot, including subject, recipients, BCC, attachments and signature elements.

- Treat a change outside the intended body text as a defect to fix before the batch is reported, even when the body edit itself is correct.

- Verify the whole batch rather than a sample when one editing operation touched several drafts, because the same operation can strip the same field from each one.

## Handle a mismatch without resending on your own

- Report a mismatch as soon as a read-back or re-read shows a dropped attachment or another missing or changed element, naming what the service accepted and what is missing.

- Prepare a corrected message for approval and wait for the user before sending it, following the sending connector approval rules exactly.

- Never resubmit the original text on your own after an approved send fails or a mismatch is found, and verify any approved corrected send the same way before reporting it.

## Report the verified state

- State DONE only after the read-back or re-read matches the checklist for the fields that route exposes, and say which mailbox and message you verified.

- State PARTIAL or BLOCKED with the missing element, what the service accepted and what you still need when any check fails or a field cannot be verified on that route.

## Alternatives for better results

- Send one message first and verify it fully when a batch shares a new attachment route or a new field shape, then apply the proven shape to the rest.

- Ask the user to forward the received message when the sent copy cannot be read back, so the recipient side settles what actually arrived.
