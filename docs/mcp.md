# Public research MCP

These five integrations were exercised with harmless public searches in Codex on 11 December 2026. Only their documented lookup behavior is part of the verification. This repository ships provider documentation rather than an installation configuration or credentials.

| Provider | Public endpoint | Verified capability | Access and terms |
| --- | --- | --- | --- |
| [OpenAI Developer Docs](https://developers.openai.com/learn/docs-mcp) | `https://developers.openai.com/mcp` | Search public developer documentation | Public documentation access. Use linked docs under their terms. |
| [Context7](https://github.com/upstash/context7/blob/master/docs/clients/codex.mdx) | `https://mcp.context7.com/mcp` | Resolve a public library and query its docs | Anonymous requests worked in verification. The provider documents account and key options for quotas. Source documentation retains upstream terms. |
| [beUI](https://beui.dev/docs/ai-agents) | `https://mcp.beui.dev/mcp` | Search for public chart components | [Terms](https://beui.dev/terms) identify free MIT components and separate Pro terms. Verify the part you plan to use. |
| [Kokonut UI](https://kokonutui.com/terms) | `https://kokonutui.com/mcp` | Search public interaction components | Provider documents free public access and MIT open-source components, with separate Pro terms. |
| [affectUI](https://www.affectui.com/docs/ai) | `https://www.affectui.com/api/mcp` | Search for a free data-summary component | The provider distinguishes a free subset and Pro access. Confirm the individual component's terms. |

## Add a provider

Use your client's documented Streamable HTTP setup. For example, Codex can add the documentation server with:

```sh
codex mcp add openaiDeveloperDocs --url https://developers.openai.com/mcp
codex mcp list
```

To add a different public provider, substitute its documented name and endpoint from the table. Review the actual server tool list and enable only documented read-only documentation or component search for this workflow. Use the client's tool controls where available. Verify with a public library, component or doc query. Keep private source, account records and credentials out of research prompts. A component lookup provides evidence and may surface install instructions; any execution needs its own authorization. [Codex MCP documentation](https://developers.openai.com/codex/mcp)

## Conditional and privileged providers

- [Mobbin](https://github.com/mobbin/skills) is conditional on a supported plan and user consent. Public substitutes appear in the [design website inventory](websites.md).
- [Figma](https://developers.figma.com/docs/figma-mcp-server/) requires account and file authorization. Check current seat and write access rules before choosing a tool.
- [Firebase](https://firebase.google.com/docs/ai-assistance/mcp-server) and [GitHub](https://github.com/github/github-mcp-server) can expose privileged data or project operations. Keep them separate from public research, and use public docs or independently approved read-only access as appropriate.
- [BoardUI](https://www.boardui.com/mcp) documents local capabilities that can write project files. Its public component pages are useful research. Additional provider tools and alternate clients remain unverified by this release.
