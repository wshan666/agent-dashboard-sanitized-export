# Agent Integration Guide

This dashboard does not auto-discover local AI tools. Agents appear in the UI only after they are listed in `config.local.json` or `config.json`.

Use `config.local.json` for real machines. It is ignored by git, so local paths, private CLI names, hostnames, and credentials stay out of the public repo.

## Quick path for another AI agent

1. Install and verify the local CLIs:

```powershell
where jvsclaw
where qclaw
where workbuddy
jvsclaw --version
qclaw --version
workbuddy --version
```

2. Create local config:

```powershell
Copy-Item config.local.example.json config.local.json
Copy-Item secrets.example.json secrets.local.json
```

3. Edit `config.local.json` so each `chatCmd` matches the real CLI syntax on that machine.

4. Validate:

```powershell
npm run check
npm start
```

5. Open `http://127.0.0.1:3456`, check `/api/agents`, and use each agent's `Check Version` action.

## Local CLI adapter

Minimal local CLI entry:

```json
{
  "id": "jvsclaw-local",
  "name": "JVSClaw",
  "icon": "JV",
  "type": "cli",
  "executable": "jvsclaw",
  "description": "Local JVSClaw CLI agent",
  "chatCmd": "powershell -NoProfile -ExecutionPolicy Bypass -File scripts\\run-cli-agent.ps1 \"{prompt_b64}\" -AgentCommand \"jvsclaw\" -InputMode Stdin",
  "chatTimeout": 300000
}
```

The dashboard replaces `{prompt_b64}` with a UTF-8 prompt payload. `scripts/run-cli-agent.ps1` decodes it and calls the target CLI.

Choose the input mode that matches the tool:

- `-InputMode Stdin`: prompt is piped to the CLI.
- `-InputMode Argument`: prompt is passed as the final command argument.
- `-InputMode Argument -PromptFlag "-p"`: prompt is passed as `-p "<prompt>"`.
- `-InputMode File -PromptFlag "--prompt-file"`: prompt is written to a temp file and passed as `--prompt-file <path>`.

Examples:

```json
"chatCmd": "powershell -NoProfile -ExecutionPolicy Bypass -File scripts\\run-cli-agent.ps1 \"{prompt_b64}\" -AgentCommand \"qclaw\" -InputMode Argument -PromptFlag \"-p\""
```

```json
"chatCmd": "powershell -NoProfile -ExecutionPolicy Bypass -File scripts\\run-cli-agent.ps1 \"{prompt_b64}\" -AgentCommand \"workbuddy\" -InputMode File -PromptFlag \"--prompt-file\""
```

## Remote agents

For SSH or Docker agents, define the host under `hosts`, then put agents under the matching host id in `agents`.

Keep real passwords in `secrets.local.json`:

```json
{
  "hostPasswords": {
    "remote-workstation": "replace-locally"
  }
}
```

Do not commit:

- `config.local.json`
- `secrets.local.json`
- chat history, logs, uploads, generated output, or backups

## Troubleshooting

- If the UI does not show an agent, confirm it is under `agents.local` or the correct host group.
- If status says not found, run `where <command>` in the same shell account that starts the dashboard.
- If chat returns empty output, switch input mode or add the CLI's required prompt flag.
- If a remote agent is unavailable, ensure the host has `"enabled": true` and the matching password is in `secrets.local.json`.
