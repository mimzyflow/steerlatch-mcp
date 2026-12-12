# Connect SteerLatch to Manus using a custom MCP server

> **Public integration guide, reviewed 12 December 2026.** Manus documents a **Custom MCP** connector option. This page explains the manual connection path, **not** an official Manus/SteerLatch catalog partnership. An authenticated Manus OAuth test has not yet been performed for this guide.

**SteerLatch pricing:** The current free offer is **3 months, up to 3 computers and 5,000 MCP calls per month, with no credit card**. After that, a **permanently free plan includes 1 computer and 1,000 MCP calls per month**. See [the official pricing page](https://www.steerlatch.com/) for current eligibility and limits. These are SteerLatch limits; the AI client may have separate plan restrictions.

## Prerequisites

1. You have a Manus account with the custom MCP server feature available in **Connectors**.
2. You have a SteerLatch account and have paired only the Mac/Windows computer you own or administer with explicit permission.
3. You can reach the hosted SteerLatch MCP endpoint by HTTPS:

```text
https://app.steerlatch.com/mcp
```

## Set up the connector

1. Sign in to Manus and open **Connectors** or, if your account uses that label, **Settings → Integrations**.
2. Look for **Custom MCP**, **Custom MCP Servers** or **Add Server**, depending on the interface, rather than assuming a built-in SteerLatch connector.
3. Enter `SteerLatch` as the display name and paste the URL above as the **server URL**.
4. Choose remote MCP / Streamable HTTP and the available supported OAuth option, where provided. **Do not invent an API key**: SteerLatch's service is protected by user OAuth.
5. Authorize the connection on SteerLatch with your own login and accept only necessary scopes and device permissions.
6. Start with a read-only validation request: *List only the computers connected to my SteerLatch account. Do not run commands or change files.*

Manus can also support API-key-based custom connectors, but a general description of the feature does **not** prove that every custom server OAuth flow is interoperable with every Manus account. If the interface only offers a static token or the authentication fails, stop and consult the official Manus custom MCP instructions rather than posting your tokens.

## Security checklist

- Verify the hostname is precisely `app.steerlatch.com`.
- Do not use any credentials provided by a third party or publish them in a repository.
- Keep command/file/screen operations on explicit per-task approval.
- Pair and select only owner-authorized devices. Use STOP and revoke on SteerLatch to end access.
- Keep the connector out of shared workspaces unless the permissions are intentionally scoped.

## Troubleshooting

| Observation | Suggested response |
| --- | --- |
| Custom MCP option missing | Check the account's plan and current connectors permissions. |
| OAuth not offered | Do not substitute a copied long-lived token. Confirm the current Manus client supports OAuth dynamic registration for this server. |
| Tools load but no device shows | Verify local SteerLatch agent pairing and permissions. |
| Actions require approval | This is expected for sensitive remote-computer operations; approve only what you intend. |

## Sources
- Manus, AI Connectors and MCP Servers for Your Apps: https://www.manus.im/features/connectors
- Manus, GitHub connector FAQ (Custom MCP): https://www.manus.im/connectors/github
- SteerLatch MCP and security guidance: https://github.com/mimzyflow/steerlatch-mcp

**Verification status:** Published as an **independent integration guide**, not Muse's unpublished draft. No official listing or complete Manus OAuth test is claimed.
