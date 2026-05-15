# Architecture

## Overview

Agent-Dashboard is a single-process Node.js application with a static frontend and a large orchestration server.

Core parts:

- Express API server
- SSE event stream for real-time UI updates
- static SPA frontend in `public/index.html`
- agent execution layer for local CLI and remote SSH/Docker agents
- workflow engine for repeated multi-step tasks
- local JSON/Markdown file storage for state and history

## Runtime model

The server starts from `server.js` and does four big jobs:

1. serves the UI and uploaded/generated files
2. loads host and agent config
3. executes agent calls locally or remotely
4. persists state in JSON files

## Execution backends

There are two main execution patterns.

### Local CLI agents

Configured with:

- `type: "cli"`
- `executable`
- `chatCmd`

These run on the same machine as the dashboard, usually through PowerShell wrappers or direct CLI commands.

### Remote agents

Configured under `hosts` and grouped by host id inside `agents`.

Common remote patterns:

- SSH CLI execution
- Docker container execution on a remote host

The app uses `ssh2` to connect and then runs the configured command template.

## Data flow

Typical chat request flow:

1. frontend calls `/api/chat/...`
2. server resolves selected agent(s)
3. server executes the configured command
4. output is normalized and appended to chat history
5. SSE broadcasts updates back to connected clients

Typical workflow flow:

1. frontend calls `/api/workflow/start`
2. server builds a task plan and prompt set
3. coder/reviewer/finalizer agents run in sequence or parallel
4. results are persisted and summarized
5. UI receives progress through SSE

## Storage

This project uses filesystem persistence rather than a database.

Important categories:

- config: `config*.json`, `secrets*.json`
- versioning: `version.json`
- runtime state: chat/history/progress JSON files
- generated assets: `output/`, `public/uploads/`
- backups: `backups/`

For the public repo, private runtime files should stay untracked.

## Public repo conventions

To support open-source publishing, the server now prefers local private config files:

- `config.local.json`
- `secrets.local.json`

Public defaults can stay in:

- `config.json`
- `config.example.json`
- `secrets.example.json`

## Known design tradeoffs

- `server.js` is intentionally central but large, so navigation can be heavy.
- The frontend is a single HTML file with embedded JS/CSS, which makes quick iteration easy but limits modularity.
- File-based state is simple for local deployment, but concurrency and long-term auditability are weaker than a database-backed design.

## Good first refactors

- split `server.js` into config, transport, workflow, and API modules
- move frontend scripts into separate files
- formalize runtime state schemas
- add automated tests around config loading and workflow routing
