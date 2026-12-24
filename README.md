# SteerLatch MCP

**Connect an AI assistant to computers you explicitly authorize.**

SteerLatch is a remotely hosted Model Context Protocol (MCP) server that lets compatible assistants access permitted files and tools on your paired computer, subject to the permissions granted on that computer. It supports authorized macOS, Windows and Linux x86_64 computers. On Linux, screen capture, mouse and keyboard availability depend on the desktop session. Sensitive actions remain subject to the application's protections, including local authorization, STOP and revocation.

This repository is the **public discovery and integration guide**, **not the source code of the SteerLatch service**. You do not need to clone or run this repository to connect.

## Official links

- Product and setup: https://www.steerlatch.com/
- Hosted MCP endpoint: `https://app.steerlatch.com/mcp`
- Official MCP Registry identity: [`com.steerlatch/steerlatch`](https://registry.modelcontextprotocol.io/v0.1/servers/com.steerlatch%2Fsteerlatch/versions/0.1.2)
- Account and computer pairing: https://app.steerlatch.com/
- Community listing: [mcp.tc SteerLatch](https://mcp.tc/i/steerlatch) (independent directory, not the hosted MCP endpoint). The publisher's complete current free-tier information is in the [official product pricing](https://www.steerlatch.com/): 3 months / 3 computers / 5,000 MCP calls per month without a card, **then 1 computer / 1,000 calls per month free permanently**. If an external listing omits the permanent tier, use this canonical pricing source.

## Connect an MCP-compatible assistant

1. Install the SteerLatch agent on the Mac, Windows or supported Linux computer you own or are authorized to manage, and grant the necessary **local** permissions.
2. Create or sign into your SteerLatch account and pair that computer.
3. In an assistant supporting **remote Streamable HTTP MCP**, add the MCP server URL:

   ```text
   https://app.steerlatch.com/mcp
   ```

4. Follow the assistant's **OAuth** sign-in flow using your SteerLatch account. Select the permitted computer when asked.
5. Approve only the scopes and machine operations you intend. Use **STOP** or revoke access whenever needed.

### Example server configuration

The exact configuration depends on the client. A client accepting `mcpServers` with a remote transport may use:

```json
{
  "mcpServers": {
    "steerlatch": {
      "type": "streamable-http",
      "url": "https://app.steerlatch.com/mcp"
    }
  }
}
```

This is an **illustrative** configuration, not a universal file format. Some clients use an interface instead of JSON; others label the transport `http`. OAuth must be completed interactively. **Never paste credentials, refresh tokens or private keys into this repository or configuration examples.**

## What the server does

- Identify the computers authorized for the connected account.
- Read, search, write and organize permitted files; run approved terminal tasks; and use screen capture, mouse and keyboard when the device and account permissions allow them.
- View or control an already-authorized computer from an iPhone or web browser after enabling remote access locally. The mobile companion is separate from the desktop agent.
- Use **SteerLatch Context Hub** to share project handoffs, notes, decisions and messages between authorized assistants across sessions. The memory lives on an owner-controlled computer.
- Build and query a **local code graph** of definitions and imports in approved JavaScript, TypeScript and Python folders, without executing the code. For example, find where a function is defined and which files import it.
- Start approved long-running jobs and check their status or logs later, including from another authorized assistant.
- On macOS and Windows, use structured app controls to select named buttons and fields, or Guide mode to point out the next step without clicking.
- Issue direct English or French commands from enabled remote control on a phone or browser, without sending the command to an AI (100 instant commands/month on Free after the trial). The My AIs view detects installed apps, not their conversations, settings or credentials.
- Save a completed operation for later replay on demand or on a schedule while the computer is on. A trial shows the proposed result before changes; ten templates are available. Replay does not make a new AI call, but computer actions still count under the selected plan. Up to 200 rows per run (Excel on Mac/Windows, CSV on supported platforms); one scheduled task on Free, up to 40 on paid plans.
- Produce an intervention report of action types, times and results from the last 24 hours, without file contents. Any customer name and notes entered for printing stay on the page.
- Keep actions bound to the selected device and user permissions.
- Offer STOP/revocation controls. STOP blocks subsequent operations; it cannot undo a completed operation.

The exact available tools, mobile companions, device support and pricing depend on the released application version and permissions. Review [How SteerLatch works](https://www.steerlatch.com/en/how-it-works/) and [the official help](https://www.steerlatch.com/en/docs/) for current details.

## Free plan

**SteerLatch pricing:** The current free offer is **3 months, up to 3 computers and 5,000 MCP calls per month, with no credit card**. After that, a **permanently free plan includes 1 computer and 1,000 MCP calls per month**. See [the official pricing page](https://www.steerlatch.com/) for current eligibility and limits. These are SteerLatch limits; the AI client may have separate plan restrictions.

## VS Code / GitHub Copilot setup

Use the native remote MCP connection in VS Code. No extension or local MCP clone is necessary. For the supported guided setup, OAuth and safe read-only testing, see the [VS Code/Copilot installation guide](docs/vscode.md). Availability in the VS Code marketplace is distinct from connecting directly to the hosted endpoint; we do **not** claim a verified gallery listing.

## Mistral Vibe, Perplexity and Manus

These are **manual custom MCP connection guides**, not official directory listings or end-to-end certified integrations. Each uses the existing hosted OAuth endpoint and requires the owner to approve device access:

- [Mistral Vibe Work and Vibe Code](docs/mistral-vibe.md)
- [Perplexity custom remote MCP](docs/perplexity.md)
- [Manus Custom MCP](docs/manus.md)

The client-specific OAuth handshakes remain to be tested with authorized user accounts. Do not copy any account tokens or bypass the client's connector security checks.

## n8n integration without a plugin

n8n ships a native **MCP Client** node with HTTP Streamable transport and MCP OAuth2 credentials. You can connect it directly to the hosted SteerLatch endpoint without installing an unverified community package.

- [Importable read-only workflow example](workflows/n8n-list-computers.json)
- [Step-by-step n8n OAuth setup and validation limits](docs/n8n.md)

The workflow is inactive by default, carries **no credentials**, and only lists the devices explicitly paired with your account.

## Directory submissions

- `server.json` describes the **already-running remote service** using its existing official registry identity; it is not an alternate server implementation.
- Maintainers and directory reviewers: this is an OAuth-protected hosted endpoint, not a local Docker container or an npm executable. Do not invent a container image or request credentials in a public GitHub issue.

## Security and reporting

Use this MCP server only on machines you are authorized to control. Remote access is consent-based; do not bypass local permission dialogs, STOP, or account/device revocation. No computer files, screenshots, command logs, access tokens or account identifiers belong in public bug reports.

For product help and the privacy policy, visit https://www.steerlatch.com/.

## License

This repository's documentation and examples are MIT licensed. The hosted SteerLatch service and its software have separate terms; publishing these docs does **not** make the proprietary application open source.
