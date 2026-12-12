# Connect SteerLatch to Mistral Vibe via MCP

> **Public integration guide, reviewed 12 December 2026.** This guide describes a supported *custom MCP* connection method, not an official Mistral catalog listing. No end-to-end account-specific sign-in or device action was executed when publishing it.

Mistral's current documentation uses **Vibe** for its work and coding experiences, while some users may still know its chat product as **Le Chat**. The steps below refer to the current custom MCP interface, not every Mistral product. Depending on the edition, you may use **Vibe Work**, **Vibe Code CLI**, or **Mistral Studio**. These interfaces have different ways of registering MCP servers.

**SteerLatch pricing:** The current free offer is **3 months, up to 3 computers and 5,000 MCP calls per month, with no credit card**. After that, a **permanently free plan includes 1 computer and 1,000 MCP calls per month**. See [the official pricing page](https://www.steerlatch.com/) for current eligibility and limits. These are SteerLatch limits; the AI client may have separate plan restrictions.

## Before you start

- Pair a Mac or Windows device you own or are authorized to administer using SteerLatch. Approve only the required local permissions.
- Use the existing HTTPS **Streamable HTTP** endpoint:
  `https://app.steerlatch.com/mcp`.
- Complete SteerLatch **OAuth** personally. Do not share an access or refresh token with third parties or paste one into a configuration file.

## Vibe Work (web)

1. Open Vibe Work and go to **Connectors**.
2. As the account/workspace admin, select **+ Add Connector**, then **Custom MCP Connector**.
3. Enter a connector name such as `steerlatch`; use the server URL `https://app.steerlatch.com/mcp`, and optionally describe the purpose as *Access only owner-authorized SteerLatch computers*.
4. Choose **Connect**. Vibe discovers the authentication method and should prompt for **OAuth 2.1** using dynamic client registration where supported.
5. Sign in to your SteerLatch account and review the OAuth consent screen. Start with **manual approval** for all tools, especially commands, files and desktop control.
6. Verify only a read-only operation first: *List the computers authorized for this SteerLatch account; do not execute commands or change files.*

The administrator may limit which connectors and functions are available. Mistral currently notes limits around dynamic tool discovery, resources and prompt templates in custom connectors. Do not assume every tool is immediately exposed.

## Vibe Code CLI (developer option)

Vibe Code CLI documents remote MCP servers and browser-based OAuth:

```sh
vibe mcp add steerlatch --url https://app.steerlatch.com/mcp
```

Follow the interactive OAuth flow. Then check status and available tools via `/mcp status` and `/mcp steerlatch` where supported. No token needs to be put into the command. Do not run these commands against someone else's computer without authorization.

## Troubleshooting

| Issue | What to check |
| --- | --- |
| Connector is invalid | The full HTTPS URL must end in `/mcp`, and the account must allow custom MCP connectors. |
| OAuth fails | Use the client-side consent flow; confirm that your environment supports dynamic client registration and standard OAuth. Never bypass consent or copy tokens from a browser. |
| Tools are missing | Verify Mistral's current feature limitations, tool permissions, SteerLatch login and device pairing. |
| Device doesn't appear | Pair and authorize it locally. Authorization to the account is not proof of permission to control every device. |

SteerLatch returns a Bearer authentication challenge and provides public OAuth Protected Resource and Authorization Server metadata at `https://app.steerlatch.com/.well-known/`. These public metadata responses were checked on 12 December 2026; **the complete Vibe OAuth handshake remains untested**.

## Sources
- Mistral Vibe Work custom MCP connectors: https://docs.mistral.ai/vibe/work/web/connectors/mcp-connectors
- Mistral Vibe Code CLI MCP servers: https://docs.mistral.ai/vibe/code/cli/mcp-servers
- SteerLatch official endpoint and usage: https://github.com/mimzyflow/steerlatch-mcp

This document does **not** claim acceptance into a Mistral/MCP official catalog or a tested application-specific partnership.
