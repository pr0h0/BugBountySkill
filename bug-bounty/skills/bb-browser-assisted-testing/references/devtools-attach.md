# Chrome DevTools MCP Attach Setup

Use this when a live target requires a user-supervised browser session, authenticated state, or manual challenge completion.

## Managed Chrome

The plugin-level `chrome-devtools` MCP entry starts a managed Chrome instance:

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@1.0.1", "--no-usage-statistics", "--redactNetworkHeaders"]
    }
  }
}
```

Equivalent Codex CLI command:

```bash
codex mcp add chrome-devtools -- \
  npx -y chrome-devtools-mcp@1.0.1 \
  --no-usage-statistics \
  --redactNetworkHeaders
```

## Existing Chrome Session

For a user-supervised session, start Chrome with a dedicated profile and debugging port:

```bash
google-chrome \
  --remote-debugging-port=9222 \
  --user-data-dir=/tmp/bug-bounty-chrome-profile
```

Then add a DevTools MCP server that attaches to that browser:

```bash
codex mcp add chrome-devtools-attach -- \
  npx -y chrome-devtools-mcp@1.0.1 \
  --browserUrl=http://127.0.0.1:9222 \
  --no-usage-statistics \
  --redactNetworkHeaders
```

Use a dedicated browser profile. Do not attach to a personal browser profile containing unrelated accounts, secrets, or private data.

## Auto-Connect

Chrome 144+ can use `--autoConnect` after the user enables remote debugging in `chrome://inspect/#remote-debugging` and accepts the permission prompt:

```bash
codex mcp add chrome-devtools-auto -- \
  npx -y chrome-devtools-mcp@1.0.1 \
  --autoConnect \
  --no-usage-statistics \
  --redactNetworkHeaders
```

Use this only when the user understands that the agent can inspect active browser content.
