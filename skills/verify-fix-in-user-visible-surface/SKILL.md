---
name: verify-fix-in-user-visible-surface
description: Verify every live change in the actual user-visible surface (rendered page, live tag hit, or live admin UI) before reporting fixed. Use after shipping UI, CSS, layout, tracking, or web fixes.
---

# Verify a fix in the user visible surface

## Pin the reference and the direction

- Write down what the user said was wrong and which way the fix has to move before editing, using the reference page, image or result the user cited.

- Verify the identity of any image or asset before acting on it, including what it shows and which page or location it belongs to.

- Capture the before state at the viewport the user reported, such as a phone width rendering, so the after state has something real to compare against.

## Verify in the surface the user sees

- Check the finished fix on the live served surface the user opens, not only in a local browser, a staging copy, a cached copy, a search result or raw source.

- Recheck the fix at the viewport class the user reported and judge crop, framing and layout there, because frame measurements alone do not always predict what a phone renders in practice.

- Compare the after state against the pinned reference and confirm the change moved in the direction the complaint required, not the opposite direction.

- Label anything seen only in a cache or in search results as unverified until a fresh live check confirms it.

## Handle a conflict between views

- Treat the user's live view as governing when it conflicts with an agent-side rendering, and report PARTIAL or BLOCKED instead of DONE.

- Diagnose the divergence before reasserting the fix, checking cache, content delivery, asset variant, viewport and locale in that order of likelihood.

- Revert or hold the change when the user view shows it moved against the pinned direction, rather than defending the agent side measurement.

## Report the verification

- State the surface checked, the viewport used, the reference compared against and whether the movement matched the pinned direction.

- Report DONE only when the live user facing surface and the comparison both pass, and name any view that could not be checked.

## Alternatives for better results

- Ask the user for a screenshot of their view when the agent rendering and the user report disagree and no shared surface can settle it.

- Use true device emulation for the reported phone class instead of resizing a desktop window, which can crop wide layouts differently.

- Label every mobile finding with its emulation class: CDP device emulation counts as true device emulation for routine and Android/Chrome-class findings, but iOS-Safari-specific findings (Safari viewport dynamics, input zoom on focus, sticky hover, WebKit quirks) are NOT verified by Chromium emulation and require the Xcode Simulator (real WebKit) on a Mac or a real device before they count as verified.
