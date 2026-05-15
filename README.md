# Agent-Dashboard

Agent-Dashboard is a Node.js dashboard for coordinating multiple AI agents from one web UI. It combines:

- shared chat and roundtable discussions
- host and agent routing
- workflow execution for code-review and PPT production
- live SSE updates
- basic backup and in-app upgrade tooling

This repository is the public, sanitized edition. Real host credentials, chat history, internal logs, and private project payloads are intentionally excluded.

## What is inside

- `server.js`: Express server, APIs, SSE, host execution, workflow logic
- `public/index.html`: single-page frontend
- `scripts/`: helper scripts for local CLI integrations and media tooling
- `config.example.json`: public example configuration
- `config.local.example.json`: local-only template for wiring JVSClaw, QClaw, WorkBuddy, or similar CLI agents
- `secrets.example.json`: example secret layout
- `docs/ARCHITECTURE.md`: system structure and request flow
- `docs/AGENT_INTEGRATION.md`: guide for adding local, SSH, Docker, or HTTP agents
- `docs/AI_HANDOFF.md`: quick-start context for another AI agent

## Quick start

1. Install Node.js 18+.
2. Install dependencies:

```powershell
npm install
```

3. Create your local config files:

```powershell
Copy-Item config.example.json config.local.json
Copy-Item secrets.example.json secrets.local.json
```

If you want to wire local agents such as JVSClaw, QClaw, or WorkBuddy immediately, start from the local agent template instead:

```powershell
Copy-Item config.local.example.json config.local.json
Copy-Item secrets.example.json secrets.local.json
```

4. Edit `config.local.json` and `secrets.local.json` for your environment.
5. Start the dashboard:

```powershell
npm start
```

6. Open [http://127.0.0.1:3456](http://127.0.0.1:3456).

To connect additional local agents such as JVSClaw, QClaw, or WorkBuddy, start with `docs/AGENT_INTEGRATION.md`.

## Available commands

```powershell
npm install
npm start
npm run check
```

## Local/private config behavior

The server loads configuration in this order:

1. `config.local.json`
2. `config.json`
3. `config.example.json`

Secrets load in this order:

1. `secrets.local.json`
2. `secrets.json`

That lets you keep real machine-specific settings outside the public repo while still shipping a runnable example.

## Main features

- Multi-agent chat with roundtable mode
- Local CLI agents and remote SSH/Docker agents
- Workflow execution with review loops
- PPT workflow with Markdown and `python-pptx` oriented outputs
- Live event stream for UI updates
- Backup and restore endpoints for dashboard self-upgrade

## Security notes

This project can execute local shell commands and remote SSH commands if you configure hosts that way. Before exposing it on any network:

- enable auth with environment variables such as `DASHBOARD_API_TOKEN`
- restrict CORS if needed
- avoid running with high-privilege host credentials
- review all agent command templates in your local config

## Validation

```powershell
npm run check
```

## Public release cleanup

The following are intentionally not part of the public repo:

- real credentials or webhooks
- private LAN addresses and host passwords
- chat transcripts and memory files
- generated outputs, backups, uploads, and test artifacts
- embedded business project snapshots under `project/`

## License

Add the license you want before publishing publicly.
