# Security policy

## Reporting

Use GitHub's private vulnerability reporting on this repository when enabled. If it is unavailable, open a public issue with a brief request for a private contact. Keep credentials, unpublished reproductions and private paths out of public issues and pull requests.

Include the version or commit, affected function, preconditions, and safe evidence such as an isolated local failure. The maintainers will use that evidence to reproduce and scope a fix.

## Trust boundaries

Use only packages named as active in the catalog for automatic discovery. Read pinned reference material in the context of the current task. New and changed upstream packages need license, content and dependency review before activation. The bundled installer works on local files, validates their expected hashes, and backs up an explicitly replaced package outside discovery. The read-only updater compares public repository metadata and leaves installations alone.

MCP connections are configured outside the library. Confirm the provider, enabled tools and data scope before making a call. See [MCP setup](docs/mcp.md).
