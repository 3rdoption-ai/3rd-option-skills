# 3rd Option Skills

Six practical skills for operators who delegate work, verify changes, and report what actually happened. Each skill names the evidence needed before advancing a task or declaring it complete.

| Skill | When to use it | Failure prevented |
| --- | --- | --- |
| [report-status-from-receipt](skills/report-status-from-receipt/SKILL.md) | Reporting execution or delegated work | Claiming a later stage than the evidence proves |
| [check-canonical-source-before-adopting](skills/check-canonical-source-before-adopting/SKILL.md) | Adopting a fact, decision, or setting | Acting on a stale or conflicting source |
| [verify-fix-in-user-visible-surface](skills/verify-fix-in-user-visible-surface/SKILL.md) | Checking a user-facing fix | Declaring a fix based only on an internal view |
| [verify-email-message-completeness](skills/verify-email-message-completeness/SKILL.md) | Sending or editing messages | Missing recipients or attachments and overstating delivery |
| [manage-delegated-run-lifecycle](skills/manage-delegated-run-lifecycle/SKILL.md) | Launching, monitoring, or stopping a run | Lost inputs, duplicate work, or runs that revive |
| [exhaust-alternate-access-routes-before-blocking](skills/exhaust-alternate-access-routes-before-blocking/SKILL.md) | A route to a target fails | Reporting a blocker before testing available routes |

## Install

Clone the repository and copy (without overwriting existing folders) into the shared skills directory:

```sh
git clone https://github.com/3rdoption-ai/3rd-option-skills.git
mkdir -p ~/.agents/skills
cp -Rn 3rd-option-skills/skills/. ~/.agents/skills/
```

For tools that read a tool-specific folder instead of `~/.agents/skills`, symlink each skill folder there:

```sh
# Shared directory (Antigravity, Codex, Grok when configured to read ~/.agents/skills)
mkdir -p ~/.agents/skills
for skill in "$PWD"/3rd-option-skills/skills/*; do ln -s "$skill" ~/.agents/skills/; done

# Claude Code (reads ~/.claude/skills by default)
mkdir -p ~/.claude/skills
for skill in "$PWD"/3rd-option-skills/skills/*; do ln -s "$skill" ~/.claude/skills/; done
```

Check your tool's current docs if it uses a different discovery path, and avoid overwriting existing skills with the same names. Before opening a PR, run:

```sh
python3 scripts/lint_skills.py
```

To check against an external private term list without committing sensitive strings, pass `--terms-file /path/to/denylist.txt` (or set `PRIVATE_TERMS_FILE`).

## Privacy

These are generic operational patterns only. Never commit personal data, client records, internal paths, or credentials.

Maintained by [Ryan Little](https://rmlittle.com) at [3rd Option Consulting](https://3rdoption.consulting).

[3rd Option Consulting](https://3rdoption.consulting) | [MIT License](LICENSE)
