# Connect SteerLatch to Perplexity with a custom MCP connector

> **Public integration guide, reviewed 12 December 2026.** Perplexity supports custom remote MCP connectors on eligible plans. This is a procedure for manually connecting a server, **not** proof that SteerLatch appears in an official Perplexity directory or that its OAuth login was tested in Perplexity.

**SteerLatch pricing:** The current free offer is **3 months, up to 3 computers and 5,000 MCP calls per month, with no credit card**. After that, a **permanently free plan includes 1 computer and 1,000 MCP calls per month**. See [the official pricing page](https://www.steerlatch.com/) for current eligibility and limits. These are SteerLatch limits; the AI client may have separate plan restrictions.

## Requirements

- A Perplexity subscription with **custom MCP connector** access (Perplexity describes Pro, Max and eligible Enterprise access; exact availability may vary by workspace).
- An owner-authorized SteerLatch account with a Mac or Windows computer already paired.
- The SteerLatch hosted remote MCP server URL:

```text
https://app.steerlatch.com/mcp
```

## Add a custom remote connector

1. Open Perplexity and sign in to the intended account.
2. Open **Account Settings → Connectors** (for managed Enterprise accounts, your administrator may need to allow custom connectors).
3. Select **Custom connector**, **+ Add MCP connector**, and choose **Remote** or the remote URL option if presented.
4. Name it `SteerLatch`, enter the server URL above, and choose **Streamable HTTP** transport.
5. Select **OAuth** when that authentication option is offered. The SteerLatch remote server supports OAuth and publishes metadata for client discovery. A client-specific registered key/secret must **not** be fabricated. If your Perplexity interface requires one, stop and follow its documented client registration flow.
6. Accept only the risks and permissions you understand, add the connector, and complete the SteerLatch OAuth authorization personally.
7. Open the connector's available tools. Initially choose **Always ask** for sensitive file, shell and desktop operations, and only allow a read-only device list for validation.

Safe test prompt:

> With SteerLatch, list the devices this account is already authorized to access. Do not run shell commands, view screenshots, or modify any file.

## If you can't add the server

- Make sure the account includes custom remote MCP connectors; a free account may not expose the feature.
- Verify that the client accepts an OAuth-enabled **Streamable HTTP** endpoint and does not require credentials you do not have.
- A 401 from `https://app.steerlatch.com/mcp` without login is expected and indicates protected access, **not** an outage.
- If the connection shows no tools, use **Re-sync tools** when available and verify authorized device pairing.
- Never paste private OAuth tokens into GitHub, chats, examples or untrusted forms.

## Limits and safety

SteerLatch is a computer-control system. A Perplexity connection does not authorize actions on unpaired machines. Keep write/terminal/screen permissions subject to manual review; use SteerLatch STOP and device revocation when necessary. There is no official Perplexity-specific SteerLatch marketplace claim here.

## Sources
- Perplexity changelog, custom MCP remote connectors (13 March 2026): https://www.perplexity.ai/changelog/what-we-shipped---march-13-2026
- Perplexity guidance for connectors: https://www.perplexity.ai/hub/blog/mcp-tools
- Example walkthrough of remote MCP setup (Docusign developer docs): https://developers.docusign.com/platform/mcp-server/perplexity
- SteerLatch MCP overview: https://github.com/mimzyflow/steerlatch-mcp

**Verification status:** Official connector capability and public SteerLatch OAuth metadata confirmed; **end-to-end Perplexity OAuth sign-in not independently tested**.
