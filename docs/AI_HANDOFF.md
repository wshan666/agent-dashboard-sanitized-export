# AI Handoff

This file is for another AI agent that needs to understand the repository quickly.

## Project intent

This app is a dashboard for orchestrating multiple AI agents from one browser UI. It is not a model runtime by itself. Its job is to route prompts, collect outputs, display progress, and coordinate workflows.

## Start here

Read these files first:

1. `README.md`
2. `server.js`
3. `public/index.html`
4. `config.example.json`
5. `docs/AGENT_INTEGRATION.md` if the goal is to connect JVSClaw, QClaw, WorkBuddy, or any other local/remote agent.

## Mental model

- `server.js` owns most backend behavior.
- `public/index.html` owns most UI behavior.
- agent definitions are configuration-driven.
- local tools such as JVSClaw, QClaw, and WorkBuddy must be added to `config.local.json`; the public config intentionally does not include private machine-specific wiring.
- host passwords are separated from public config.
- most state is persisted to local files, not a database.

## Important concerns

- commands in config can execute locally or over SSH
- the app can expose generated files and uploads over HTTP
- workflow prompts are embedded in backend logic
- backup and self-upgrade features touch live source files

## If you are changing behavior

- inspect both `server.js` and `public/index.html`
- search for the relevant API route and the matching frontend caller
- keep config changes compatible with the `config.local.json` override pattern
- avoid committing generated runtime data

## If you are publishing or reviewing publicly

Check for:

- hard-coded secrets
- webhook URLs
- local IPs or internal hostnames
- real chat history
- bundled customer or business project data
- logs that include prompts or tokens

## Minimal validation

```powershell
npm run check
```

If you change config loading or routing, also smoke-test:

1. `/api/health`
2. `/api/config`
3. UI load at `/`

## Current public-repo posture

This repository is prepared as a sanitized public version:

- example config is committed
- local/private config is ignored
- runtime data and private project payloads are ignored

If a local environment needs real connectivity, create `config.local.json` and `secrets.local.json`.
