# Agent-Dashboard Notes

## Scope

This repository is the public version of Agent-Dashboard. Keep private runtime data, local credentials, and embedded business project content out of commits.

## Key files

- `server.js`: backend orchestration and APIs
- `public/index.html`: frontend UI
- `config.example.json`: public config template
- `docs/ARCHITECTURE.md`: system overview
- `docs/AI_HANDOFF.md`: quick AI-oriented guide

## Working rules

- prefer editing the public template files, not generated runtime data
- keep real secrets in `*.local.json`
- do not commit logs, chat history, uploads, backups, or `project/`
- validate backend syntax with `npm run check`

## Release goal

The intended public repository name is `Agent-Dashboard`.
