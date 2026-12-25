# Connect SteerLatch to VS Code / GitHub Copilot via MCP

**Status (12 December 2026):** setup instructions based on the official VS Code documentation and the already-published SteerLatch remote MCP endpoint. An interactive VS Code/Copilot OAuth end-to-end test has **not** yet been completed by this publisher. Do not treat this guide as confirmation of an official GitHub MCP Registry gallery card or a built-in Copilot connector.

## Requirements

- A compatible VS Code release with Copilot MCP support and an authenticated Copilot session.
- A SteerLatch account and a Mac, Windows or Linux computer already paired with SteerLatch, with the permissions you choose to grant.
- Access to **`https://app.steerlatch.com/mcp`** over HTTPS. This is a hosted **Streamable HTTP MCP** server using **OAuth**. You do not need to clone, run, or install a second MCP server from this repository.

## One click

[Install SteerLatch in VS Code](https://vscode.dev/redirect/mcp/install?name=steerlatch&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapp.steerlatch.com%2Fmcp%22%7D). VS Code opens and shows the server before you add it.

## Add the remote endpoint by hand

1. In VS Code, choose the **Copilot** session target.
2. Open the Command Palette, run **Chat: Open Customizations**, select **MCP Servers** and then **Add Server**.
3. Choose **HTTP (HTTP or Server-Sent Events)** as the connection type.
4. Enter this URL as the server endpoint:

   ```text
   https://app.steerlatch.com/mcp
   ```

5. Choose a clear ID, for example `steerlatch`. Select **Global / Copilot Global** for your own VS Code profile if supported, or choose the appropriate user/workspace scope. Avoid committing user credentials or personal computer identifiers to a shared workspace.
6. Review the publisher URL and trust prompt, then complete the **OAuth sign-in** with the correct SteerLatch account. Select only owner-authorized devices and approve only the operations you intend.
7. For a first check, ask Copilot:

   > Use SteerLatch to list only the computers authorized for this account. Do not execute shell commands, read files, or click the desktop.

   The read-only MCP tool for this is `operatorlane_list_devices`. Granting read access does not imply consent to more powerful tools.

**Stop and revoke:** For a connected computer, use SteerLatch's local STOP/revocation controls before disconnecting or changing its authorization. STOP prevents future operations; it cannot reverse a completed command.

## Registry discovery versus direct connection

SteerLatch has an existing official MCP Registry identity, **`com.steerlatch/steerlatch`**, version `0.1.3`:

https://registry.modelcontextprotocol.io/v0.1/servers/com.steerlatch%2Fsteerlatch/versions/0.1.3

VS Code supports an **MCP gallery lookup** in supported configurations. Gallery availability depends on the active registry, GitHub Feed rollout and your organization policy. A registration in the official MCP Registry does **not** prove that the server is already searchable in every version of the VS Code/GitHub Copilot gallery.

When an active gallery contains the exact registered name, the following lookup deep link can open its details for review; otherwise, use the direct URL method above:

```text
vscode:mcp/by-name/com.steerlatch/steerlatch
```

This deep link does not silently authorize or install the server.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Server not visible in marketplace | Use **Add Server > HTTP** directly; gallery availability and listing are separate from transport compatibility. |
| OAuth authorization fails | Verify the endpoint and complete the interactive owner-approved OAuth flow. Never paste access/refresh tokens into chat, GitHub issues or a shared configuration. |
| Tools are missing | Verify connected SteerLatch account, device pairing, active client permissions, and current server health. Different assistant clients may expose different tool sets. |
| VS Code trust prompt | Read and approve only a verified endpoint and intended permissions; don't disable trust checks to force a connection. |
| Wrong machine selected | Explicitly select the correct authorized device; use STOP/revoke if access is not intended. |

## Upstream references

- [VS Code: Add and use MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- [VS Code: Integrate MCP servers with Copilot](https://code.visualstudio.com/api/extension-guides/ai/mcp)
- [GitHub: Extend Copilot Chat with MCP](https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/extend-copilot-chat-with-mcp)
- [SteerLatch public MCP guide](https://github.com/mimzyflow/steerlatch-mcp)

**Security and scope:** This repository contains only public documentation and examples. It does not publish SteerLatch's proprietary core, user data or credentials. Remote control of devices is restricted to their legitimate owners and authorized users. No account enrollment, store submission or external gallery approval is claimed by this document.
