# Development Skills Library

### Give your AI a better way to work.

A curated library of skills, practical instructions and expert workflows for **LLMs, AI assistants and AI agents**. Whether you use AI to write, research, create presentations, design something, plan a project or build software, this library helps you give it more relevant guidance instead of starting from scratch every time.

You don't need to be a developer to use it. Start with a task, find a relevant skill and share its instructions with your AI.

**23 ready-to-install skill packages · 315 indexed upstream entries · 35 source repositories**

[Explore all skills](MASTER_SKILLS_CATALOG.md) · [Start with a chat assistant](#quick-start-no-coding-required) · [Install skills for agents](#for-ai-agents-and-coding-assistants)

## What is an AI skill?

Think of a skill as a playbook you can give your AI. It tells the AI how to approach a particular kind of task, what good work looks like, what to check and which mistakes to avoid.

A prompt tells your AI **what you want**. A skill gives it additional guidance on **how to do it well**.

For example, instead of simply asking your AI to make a presentation, you can give it a presentation skill and ask it to follow a structured process for organizing information, designing slides and reviewing the final result.

Skills provide guidance; they do not retrain your model, guarantee better answers or give it new tools or permissions automatically.

## What can you use it for?

Start with what you want to accomplish, not the technology you use.

| I want to… | Skills and guidance to look for |
| --- | --- |
| Get more useful AI responses | Define goals, improve prompts, select relevant guidance and review AI outputs |
| Write and communicate better | Natural writing, plain language, document coauthoring, internal communications and interface copy |
| Create documents, slides and spreadsheets | Document, PDF, presentation and spreadsheet workflows |
| Research and organize information | Search, knowledge capture, research documentation and meeting intelligence |
| Make better visual content | Branding, typography, color, layout, image creation and creative design |
| Design products, websites or apps | User research, journey mapping, design thinking, accessibility, interface reviews and prototypes |
| Plan and manage projects | Goal definition, task routing, documentation and turning specifications into implementation plans |
| Build or evaluate AI agents | Agent feature reviews, skill creation, tool permissions, evaluations and failure recovery |
| Build better software | Architecture, debugging, code review, testing, APIs and data reliability |
| Improve security and reliability | Authentication, defensive security reviews, threat modeling and dependency checks |

These are examples drawn from the bundled library and the upstream index. Some require particular tools, accounts or environments. Not every example is an installable package.

**[Browse the full skill catalog →](MASTER_SKILLS_CATALOG.md)**

## Quick start: no coding required

You can use the library with a regular AI chat, such as ChatGPT, Claude, Gemini or another LLM that accepts text or files.

1. Open the [skill catalog](MASTER_SKILLS_CATALOG.md) and find a skill related to your task.
2. Open its `SKILL.md` file. Review the instructions, any companion files and the listed usage boundaries.
3. Share the relevant instructions with your AI: paste the text, attach the files, or provide the link if your assistant can actually open it.
4. Describe your task and ask the AI to apply the skill. Review its result and ask for changes where needed.

No terminal, installation or coding is required for text-based use. Some skills describe actions that need additional tools; a chat assistant can only perform actions its environment supports.

### Try this prompt

Share the relevant skill files or the catalog link with your AI, then use a prompt like this:

> My goal is: [describe what you want to achieve].
>
> Find the most relevant skill from this library, or use the skill files I attached. Read the full instructions and any necessary references before starting.
>
> Apply the guidance to my task, adapt it to my context and explain how you checked the result. If you cannot access a required file or tool, tell me rather than guessing.

### A few things you could try today

- **Writing:** Rewrite a draft so it sounds clear, natural and easy to understand.
- **Presentations:** Turn rough notes into a well-organized presentation with a consistent visual style.
- **Design:** Review a landing page or screenshot for readability, spacing and visual hierarchy.
- **Research:** Organize source material into a structured brief and identify gaps in the evidence.
- **AI workflows:** Evaluate an agent's proposed actions, permissions and recovery behavior.

If you regularly work on the same project, keep the relevant instructions alongside your project files. For ChatGPT Projects, see the [project setup and retrieval guide](NOW_PROJECT_SKILL_ROUTER.md). A repository link alone does not install skills or grant access to your files.

## Explore the skills

There are two parts to this library:

- **23 bundled skills:** Complete packages available in this repository, with instructions, companion files and license evidence. Seventeen are sourced from upstream projects (five from Better Interface and Humbleteam Design Review, plus twelve MIT-licensed workflow skills from Astra 6.3) and six are original packages.
- **315 upstream entries:** A curated index across 35 repositories, linked to exact source revisions. These are not 315 locally bundled or ready-to-install packages.

### Ready-to-use bundled skills

These are a good starting point when you want to open a complete skill directly.

| Skill | What it helps with |
| --- | --- |
| [Better Writing](skills/better-writing/SKILL.md) | Make interface messages, labels, errors and recovery instructions clearer |
| [Better Layout](skills/better-layout/SKILL.md) | Organize content with better spacing, alignment and visual hierarchy |
| [Better Typography](skills/better-typography/SKILL.md) | Make text readable and handle font sizes, wrapping and different screens |
| [Better Colors](skills/better-colors/SKILL.md) | Use color consistently and improve contrast and accessibility |
| [Design Review](skills/design-review/SKILL.md) | Review a design using evidence rather than personal taste alone |
| [Interface Evidence](skills/interface-evidence/SKILL.md) | Check usability, interaction, accessibility and motion |
| [Development Routing](skills/development-routing/SKILL.md) | Find the most relevant guidance for a task and verify decisions |
| [Agent Feature Review](skills/agent-feature-review/SKILL.md) | Review AI agent capabilities, permissions, evaluations and failure handling |
| [Reliable API Review](skills/reliable-api-review/SKILL.md) | Improve how software handles authorization, errors, retries and duplicate requests |
| [Data Consistency Review](skills/data-consistency-review/SKILL.md) | Protect data during updates, synchronization and migrations |
| [Skill Library Maintenance](skills/skill-library-maintenance/SKILL.md) | Review changes, sources, licenses and skill releases |
| [Astra Task Brief](skills/astra-task-brief/SKILL.md) | Turn a rough request into a clear brief with Goal, Context, Constraints, Done when and a proof command |
| [Astra Spec First](skills/astra-spec-first/SKILL.md) | Plan larger features with a short spec and HTML mockup before writing code |
| [Astra UI](skills/astra-ui/SKILL.md) | Build UI matching an accepted concept and check desktop and mobile renders |
| [Astra Motion](skills/astra-motion/SKILL.md) | Plan web animation or short video and inspect key frames and reduced motion |
| [Astra Refactor](skills/astra-refactor/SKILL.md) | Refactor or migrate code one theme per pass with regression checks |
| [Astra Code Review](skills/astra-code-review/SKILL.md) | Write invariant-based review rules with safe paths and review diffs |
| [Astra Security](skills/astra-security/SKILL.md) | Draft `SECURITY.md` and a threat model, review code and evaluate opt-in sandbox rules |
| [Astra Verify Done](skills/astra-verify-done/SKILL.md) | Run real proof commands, check Done when, review the diff and note gaps |
| [Astra Subagents](skills/astra-subagents/SKILL.md) | Plan bounded parallel work across subagents with one writer per file |
| [Astra Wiki](skills/astra-wiki/SKILL.md) | Keep a concise `docs/wiki` so future sessions start with prior project context |
| [Astra Tune Instructions](skills/astra-tune-instructions/SKILL.md) | Audit and trim legacy `AGENTS.md` and prompt files with backups and diffs |
| [Astra Retro](skills/astra-retro/SKILL.md) | Prevent repeated agent mistakes with one concrete `AGENTS.md` line |

### More skills from the upstream catalog

Search the [full catalog](MASTER_SKILLS_CATALOG.md) for the names below. These examples are indexed references, not bundled installs.

| Category | Example skill names |
| --- | --- |
| AI prompts and workflows | `define-goal`, `enhance-prompt`, `skill-creator`, `discernment-nudge` |
| Writing and communication | `natural-writing`, `plain-writing`, `doc-coauthoring`, `internal-comms` |
| Documents and productivity | `docx`, `pdf`, `pptx`, `slides`, `xlsx` |
| Research and knowledge | `search`, `notion-knowledge-capture`, `notion-meeting-intelligence`, `notion-research-documentation` |
| Creative and visual work | `brand-guidelines`, `canvas-design`, `imagegen`, `algorithmic-art`, `theme-factory` |
| Product and experience design | `design-thinking`, `ux-research`, `ux-strategy`, `journey-mapping`, `accessibility-audit` |
| Engineering and quality | `debugging-strategies`, `code-review-excellence`, `api-design-principles`, `test-audit` |
| Security and reliability | `security-best-practices`, `security-threat-model`, `auth-implementation-patterns`, `supply-chain-risk-auditor` |
| Codex-specific Astra references | `astra-persistent-mode`, `astra-overnight`, `astra-evals` (`conditional`), `astra-pick-effort` (`reference-only`) |

Some catalog entries are conditional. Check their status, dependencies and licenses before using them. This library does **not** automatically install upstream `AGENTS.md` blocks, Codex model profiles (`astra.config.toml`) or third-party installers.

<details>
<summary>What do the catalog statuses mean?</summary>

| Status | Meaning |
| --- | --- |
| Active | Distributed here and available for selective installation |
| Reference-only | Linked to a pinned upstream source for reference, not installed by this library |
| Conditional | Requires additional dependency, account, runtime or permission checks |
| Staged | Requires further review before distribution |
| Rejected | Excluded from selective installation; not a recommended usage path |

Use the [JSON manifest](SKILLS_MANIFEST.json) or [CSV inventory](SKILLS_MANIFEST.csv) to inspect individual entries and their documented boundaries.

</details>

## For AI agents and coding assistants

If you use Codex, Claude Code, Cursor or another compatible Agent Skills client, you can install only the bundled skills you need rather than loading the entire collection.

For AI agents reading this repository directly, start with [AGENTS.md](AGENTS.md), [llms.txt](llms.txt) or the [task router](SKILL_ROUTING.md). Select a primary skill and the smallest set of relevant companions. Read the complete instructions and resources, respect the actual project rules and tool permissions, and verify the outcome.

### Install a skill

From a trusted release checkout, with Python 3.10 or newer:

```sh
python -B tools/library.py list typography
python -B tools/library.py inspect better-typography
python -B tools/library.py install better-typography --client codex --dry-run
python -B tools/library.py install better-typography --client codex
```

The installer uses Python's standard library and copies only selected bundled packages.

| Client | How to use it |
| --- | --- |
| Codex | Selective installer with Codex discovery paths (`~/.agents/skills`) |
| Antigravity | Reads complete `SKILL.md` folders from `~/.agents/skills` (shared directory; avoid duplicate installs) |
| Claude Code | Selective installer with Claude Code discovery paths |
| Cursor | Selective installer with Cursor discovery paths |
| Other Agent Skills clients | Use an explicit destination matching the client's documentation |
| ChatGPT and other chat-based LLMs | Read or attach instructions and companions; no local installation required |

Native client discovery was exercised in an isolated Windows Codex session. Claude Code and Cursor discovery have not yet been verified. Actual skill support depends on the client and version.

Use `groups` to browse small task groups, `stage` to inspect packages separately and `verify` to check an installation against package hashes. Replacing an existing skill tree requires an explicit digest and creates a rollback copy.

[Full installation, verification and rollback guide](docs/agents.md)

## For developers and technical teams

The library also supports software design, architecture, debugging, security, data consistency and testing.

| Task | Where to start |
| --- | --- |
| Improve an interface | [Better Typography](skills/better-typography/SKILL.md), [Better Layout](skills/better-layout/SKILL.md) |
| Review an API or authentication flow | [Reliable API Review](skills/reliable-api-review/SKILL.md) |
| Plan a big build or refactor safely | [Astra Spec First](skills/astra-spec-first/SKILL.md), [Astra Refactor](skills/astra-refactor/SKILL.md) |
| Review code, security or final verification | [Astra Code Review](skills/astra-code-review/SKILL.md), [Astra Security](skills/astra-security/SKILL.md), [Astra Verify Done](skills/astra-verify-done/SKILL.md) |
| Protect data and synchronization | [Data Consistency Review](skills/data-consistency-review/SKILL.md) |
| Evaluate an AI-powered feature | [Agent Feature Review](skills/agent-feature-review/SKILL.md) |
| Choose the right engineering guidance | [Task routing](SKILL_ROUTING.md) |

For design and technical research, see the [design reference websites](docs/websites.md), [public MCP documentation](docs/mcp.md) and [reference notes](docs/reference-notes.md). Use authorized tools, keep private source out of public research prompts and verify changes in the actual browser, device or an allowed synthetic environment.

## Trust, safety and maintenance

Skills are third-party instructions or original guidance, not guarantees. Review them before use, especially when they request commands, external access, credentials or changes to files. Do not grant unnecessary permissions, and verify important results independently.

The library keeps upstream source revisions, usage boundaries, license evidence and package checksums. A public checker reports upstream changes for review; releases require separate license, dependency and content review, verified package trees, rollback evidence and publication approval.

The published **v0.1.0** package and installer checks passed hosted CI on Windows, Linux and macOS. [Release CI evidence](https://github.com/Barishbuilds/development-skills-library/actions/runs/48738170444) · [Changelog](CHANGELOG.md)

Original tooling and guidance are under the [MIT license](LICENSE). Bundled third-party material retains its original notices; upstream references remain subject to their respective licenses.

[Maintenance](docs/maintenance.md) · [Security](SECURITY.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [License and hash manifest](catalog/license-manifest.json)

## Explore the repository

| Resource | What it contains |
| --- | --- |
| [Full catalog](MASTER_SKILLS_CATALOG.md) | Human-readable index of all entries |
| [Skills manifest](SKILLS_MANIFEST.json) / [CSV](SKILLS_MANIFEST.csv) | Structured skill metadata, sources and status |
| [skills/](skills) | Bundled instructions, companions and licenses |
| [Task routing](SKILL_ROUTING.md) | Guidance for choosing skills |
| [docs/](docs) | Setup, research and maintenance documentation |
| [catalog/](catalog) | Source pins and reviewed file lists |
| [tools/](tools) / [tests/](tests) | Installer, updater, validation and tests |
| [AGENTS.md](AGENTS.md) / [llms.txt](llms.txt) | Navigation for AI agents and LLMs; client support varies |
| [LIBRARY_VERSION.json](LIBRARY_VERSION.json) | Approved release and verification evidence |

## Contribute

Found a useful skill, a better workflow or an improvement to the library? Open an issue or submit a contribution with its source and usage details.

Future work includes validating more clients, adding useful companion references and expanding the library after source, license and safety reviews.

[Contribution guide](CONTRIBUTING.md) · [Open an issue](https://github.com/Barishbuilds/development-skills-library/issues)

## Specialized skills: Flutter and Dart

For developers building mobile and cross-platform applications, the upstream catalog also includes dedicated Flutter and Dart guidance for architecture, state management, responsive layouts, accessibility, animations, testing, performance, security and native integrations.

Search the [full catalog](MASTER_SKILLS_CATALOG.md) for `flutter-architecture`, `flutter-state-management`, `flutter-accessibility`, `flutter-animation`, `flutter-testing`, `flutter-performance` and related Dart entries. Start with [Interface Evidence](skills/interface-evidence/SKILL.md) for a bundled review workflow, then consult the [task router](SKILL_ROUTING.md) for native-specific guidance. Check each upstream entry's status before using it.
