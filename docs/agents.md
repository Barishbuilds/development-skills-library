# Install and use Agent Skills

The installer needs Python 3.10+. Run it from the root of a trusted checkout. Start with a dry run and inspect the Skill and its companions. Windows package lifecycle checks have been run locally. macOS and Linux use the same standard-library code. The validation workflow is configured for those runners, and client discovery differs by version.

| Client | User-scope destination | Project-scope destination | Loading |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills` | `.agents/skills` | Start or refresh the session and ask for the selected Skill. [Codex Skill docs](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity | `~/.agents/skills` | `.agents/skills` | Discovers `SKILL.md` directories from `~/.agents/skills` directly alongside built-in skills. Do not duplicate into Codex-only plugin paths. |
| Claude Code | `~/.claude/skills` | `.claude/skills` | Invoke the installed Skill by name or ask Claude to use it. [Claude Code Skill docs](https://code.claude.com/docs/en/skills) |
| Cursor | `~/.cursor/skills` | `.cursor/skills` | Use the Skills list or refer to the installed Skill in Agent mode. Confirm the search path in your client version. [Cursor Skill announcement](https://prod.cursor.com/changelog/2-4) |
| Other Agent Skills clients | Use its documented user directory | Use its documented project directory | Copy the complete folder with `--dest`. Check [the Agent Skills specification](https://agentskills.io/specification) and your client's discovery rules. |

```sh
python -B tools/library.py groups
python -B tools/library.py stage --group backend --dest ../skills-inspection
python -B tools/library.py install better-typography --client claude --project ../my-app --dry-run
python -B tools/library.py install better-typography --client claude --project ../my-app
python -B tools/library.py verify better-typography --dest ../my-app/.claude/skills
```

A matching installed tree is preserved. A collision prints its current tree digest and stops before writing. If you have decided to replace that exact version, repeat an install for one Skill with `--replace-tree` set to the reported digest. The tool writes a verified rollback copy outside the Skill directory and prints its path. A dry run checks known package dependencies, name collisions and bundle checksums before a copy.

Use the exact backup path printed by the installer for rollback.

```sh
python -B tools/library.py uninstall better-typography --dest ../my-app/.claude/skills --dry-run
python -B tools/library.py uninstall better-typography --dest ../my-app/.claude/skills
python -B tools/library.py rollback ../my-app/.claude/skill-library-backups/example-backup --dest ../my-app/.claude/skills
```

The placeholder backup path above represents a directory created by install or uninstall. A modified active tree blocks rollback; preserve those edits and inspect the discrepancy. Pass `--backup-dir` to choose a separate backup location. For ChatGPT knowledge retrieval, use the [Project router](../NOW_PROJECT_SKILL_ROUTER.md).
