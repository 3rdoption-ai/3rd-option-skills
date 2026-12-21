---
name: exhaust-alternate-access-routes-before-blocking
description: Enumerate and live-test available access routes before reporting a blocker. Use when a tool, API, login, or portal returns an access or auth error.
---

# Exhaust Alternate Access Routes Before Blocking

## Enumerate the routes before touching the blocked one again

- List every route that could reach the target before reporting a blocker, covering the connector or API route, the credential vault, a delegated or shared mailbox permission held by an account you can already reach, and a live signed-in session on another machine you control.

- Check whether the item you need is already reachable in a mailbox or account you hold, such as a sign in link or a message sent to an account with a working connector, before fighting a login wall on the service itself.

- Treat a single route failure, such as an API 403, a passkey wall or an expired session, as a failure of that route only and move to the next route on the list instead of escalating.

- When a primary credential vault fails on a service login, check any other approved secret store before concluding the account is dead, compare provenance both directions (either copy can be stale), and store secrets only inside approved vaults (never in chat).

## Prove each route with a live read

- Test each candidate route with one harmless live read, such as reading the target message, listing the target folder or opening the shared mailbox, and record whether it worked, failed or was never tried.

- Verify a shared or delegated route in its own post state, such as the shared mailbox Sent Items after a send, rather than trusting the sending account view.

- Mark a route dead only after its live test fails, and write down the exact failure so no later worker retries a proven dead route.

- Keep the working route as the standing route for that service once it is proven, and name it in the report so the next task starts there instead of at the blocked UI.

## Report blocked only with the proof trail

- Report BLOCKED on access only when every enumerated route has a recorded live test result, and include the route table of works, broken and user only steps in the report.

- Name the exact single user step that remains when a route truly needs the user, such as one re-authentication or one MFA sitting, instead of a general claim that access is blocked.

- Surface a user only step promptly and repeatedly until it clears, rather than parking the task quietly behind it.

- Correct a blocker report in the same thread when a later route works, stating which route carried the task and that the earlier wall was route specific.

## Alternatives for better results

- Start with the route that already holds a live session or a registered credential, because it usually settles the task in minutes while a fresh login attempt can stall for hours.

- When the working route is a signed in browser session on another machine, attach to the approved session instead of launching a new browser.

- Record proven routes and proven dead routes in the working notes for the workstream, so the enumeration gets shorter and faster on each repeat task.

## Example route categories

- Direct APIs and CLIs
- MCP or native connectors
- Approved secret managers
- Signed-in browser sessions
