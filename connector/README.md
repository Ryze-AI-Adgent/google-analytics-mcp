# Ryze AI connector

This plugin adds the Ryze AI remote MCP server, `https://connector.get-ryze.ai/mcp`, to Claude Code under the name `ryze`. The plugin stores the server address.

Ryze AI is an AI marketer that runs your SEO and paid ads from your connected accounts. Through the connector you can ask about your Google Analytics 4 data, Search Console and ad accounts without exporting reports. One connection can cover several workspaces, for example one per client. Available tools depend on the platforms connected in the workspaces you select.


## Install

Add this repository's marketplace, then enter this command at the Claude Code prompt:

```
/plugin install ryze-connector@google-analytics-mcp
```

In Claude.ai or Claude Desktop, add the Ryze URL as a custom web connector under **Customize > Connectors**, then select and authorize the relevant Ryze workspace. See the provider's setup steps. [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=connector_readme_claude)

Start a new chat after connecting. If a newly connected platform is missing, reconnect Ryze and start a new chat.

The local check covered the Claude Code skills plugin and sample CSV reports. It did not cover hosted authorization, live reads or account actions.

## Permissions

Ryze splits its tools into read-only tools, which change nothing in your accounts, and write or delete tools, which can change live campaigns. Ryze's Google Analytics tools are read-only, and the GA4 skills in this repository only read. Keep tool approval on in your agent; in Claude, set the write and delete tools to Needs approval so Claude asks first ([Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=connector_readme_permissions)). Disconnect Ryze in Claude to remove its access in that client.

To remove the plugin: `/plugin uninstall ryze-connector@google-analytics-mcp`.
