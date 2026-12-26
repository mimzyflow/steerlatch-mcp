<p align="center"><a href="https://www.steerlatch.com/en/"><img src="assets/banner.jpg" alt="SteerLatch, you stay in control" width="760"></a></p>

<h1 align="center">SteerLatch MCP server</h1>

<p align="center"><strong>Let ChatGPT, Claude, Claude Code, Cursor or any MCP client work on your own Mac, Windows PC or Linux computer, with a STOP button.</strong></p>

<p align="center">
  <a href="https://app.steerlatch.com/?lang=en#signup">Create a free account</a> ·
  <a href="https://www.steerlatch.com/en/how-it-works/">How it works</a> ·
  <a href="https://www.steerlatch.com/en/docs/">Help</a> ·
  <a href="README.fr.md">Français</a>
</p>

<p align="center">
  <a href="https://cursor.com/install-mcp?name=steerlatch&config=eyJ1cmwiOiJodHRwczovL2FwcC5zdGVlcmxhdGNoLmNvbS9tY3AifQ%3D%3D"><img src="https://cursor.com/deeplink/mcp-install-dark.svg" alt="Install in Cursor" height="32"></a>
  <a href="https://vscode.dev/redirect/mcp/install?name=steerlatch&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapp.steerlatch.com%2Fmcp%22%7D"><img src="https://img.shields.io/badge/VS_Code-Install_SteerLatch-0098FF?style=for-the-badge" alt="Install in VS Code" height="32"></a>
  <a href="https://lmstudio.ai/install-mcp?name=steerlatch&config=eyJ1cmwiOiJodHRwczovL2FwcC5zdGVlcmxhdGNoLmNvbS9tY3AifQ%3D%3D"><img src="https://files.lmstudio.ai/deeplink/mcp-install-light.svg" alt="Add to LM Studio" height="32"></a>
</p>

SteerLatch is a hosted remote MCP server. Your AI connects to one address, `https://app.steerlatch.com/mcp`, and reaches the computers you linked to your account: files, terminal, screen, mouse, keyboard and app buttons, within the rights you give it.

- **Any place, any AI.** Write from your phone, the office PC does the work. No port to open: the computer connects out to SteerLatch.
- **Several computers, one conversation.** Every answer says which computer the action ran on.
- **Works with free AI plans** of ChatGPT, Claude and Grok, and with Muse.

## A real example: the bug that only exists on Linux

<p align="center"><img src="assets/mac-to-linux.gif" alt="Replay: a test passes on a Mac, fails on a Linux server because of a capital letter in a file name, is fixed there, and passes on both" width="760"></p>

Claude Code ran the same test on a Mac and on a Linux server, found the cause and fixed it, from one window. [Read the full test](https://www.steerlatch.com/en/news/claude-code-another-computer-mac-linux/).

## Get started

**1. Link a computer.** [Create a free account](https://app.steerlatch.com/?lang=en#signup), then install the SteerLatch agent on the Mac, Windows PC or Linux (x86_64) computer you want to reach. On Windows it is also on the [Microsoft Store](https://apps.microsoft.com/detail/9pkgj3kgs0pd).

**2. Connect your AI.** You sign in once in the browser and choose the access level: full, read-only or custom.

| Your AI | How to connect |
| --- | --- |
| ChatGPT | [Official plugin](https://chatgpt.com/plugins/plugin_asdk_app_6aef0117c568819193d8a33fad49d108), then **Install** |
| Claude (web, desktop, mobile) | [Open the prefilled connector](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=SteerLatch&connectorUrl=https%3A%2F%2Fapp.steerlatch.com%2Fmcp), then **Add** |
| Claude Code | `claude mcp add --transport http --scope user steerlatch https://app.steerlatch.com/mcp`, then `/mcp` to sign in. [Details](docs/claude-code.md) |
| Codex | `codex mcp add steerlatch --url https://app.steerlatch.com/mcp`. [Details](docs/codex.md) |
| Gemini CLI | `gemini mcp add --transport http --scope user steerlatch https://app.steerlatch.com/mcp`, then `/mcp auth steerlatch` |
| Cursor, VS Code, LM Studio | The buttons above. Details for [Cursor](docs/cursor.md) and [VS Code](docs/vscode.md) |
| Muse | [Ask Muse to add it](https://www.steerlatch.com/en/news/connect-muse-steerlatch-computer/) |
| n8n | [Native MCP Client node](docs/n8n.md), with an [example workflow](workflows/n8n-list-computers.json) |
| Mistral Vibe, Perplexity, Manus | [Mistral](docs/mistral-vibe.md) · [Perplexity](docs/perplexity.md) · [Manus](docs/manus.md) (setup guides, sign-in not tested by us yet) |
| Another MCP client | Remote server, Streamable HTTP, OAuth, address `https://app.steerlatch.com/mcp` |

<details>
<summary>JSON configuration, for clients that use a file</summary>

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

Some clients write the type `http`. There is no key to paste: the sign-in page opens in your browser.
</details>

**3. Try it.** Start with a request that changes nothing:

> With SteerLatch, list my computers and tell me which ones are switched on.

## What to ask next

- "Sort my Downloads folder by type: PDFs, images, documents."
- "Find the March electricity bill on my computer and summarise it."
- "Look at my screen and explain this error message."
- "Run the tests on my Linux server and compare with the result here."
- "Read each PDF quote in this folder and add the customer and the total to Tracking.xlsx. Save the task so that I can run it again." The saved task then runs [without any AI](https://www.steerlatch.com/en/templates/).

## Tools

| Area | Tools |
| --- | --- |
| Computers | list, select and check your computers |
| Files | read, write, edit, move, search, create folders |
| Terminal | run commands, follow their output, answer prompts, long jobs with logs |
| Screen | capture, wait for a change, on-screen guide with arrows |
| Mouse and keyboard | click, drag, scroll, type, shortcuts |
| App buttons (Mac and Windows) | find a button or a field by its name, press it, fill it in |
| Memory | notes, decisions and messages shared between your AIs, code graph for JavaScript, TypeScript and Python |
| Saved tasks | replay a finished job without AI, on demand or at a set time |

On Linux, screen, mouse and keyboard depend on the desktop session.

### Owner controls and dashboard features

- **Remote control:** from a phone or browser, take over an already paired and authorized Mac or Windows PC while an AI works. Enable remote access on that computer first; local OS permissions still apply.
- **Context Hub:** share summaries, notes, decisions and messages between AIs across sessions. Memory stays on the computer the owner chooses; data sent to a cloud AI may also reach that provider. The local code graph reads authorized JavaScript, TypeScript and Python folders without executing the code.
- **Dashboard:** instant commands without AI, detection of installed AI apps (presence only), saved tasks and a work report covering the previous 24 hours. Saved tasks require the computer to be on and their computer actions still count towards the plan.

These are product features, not a claim that every dashboard feature is a separate MCP tool. [Explore the ten features and their limits](https://www.steerlatch.com/en/how-it-works/).

## You stay in control

- **STOP** on the computer or on your phone blocks every new action. It does not undo a finished one.
- **Remove** an AI or a computer at any time from your account.
- **Your files stay on your computer.** What goes to your AI (a file extract, command output, a screenshot) crosses our relay in memory only: it is never stored there. Your AI keeps its conversations under its own rules.
- Begin with a test folder, keep a backup, and only link computers you are allowed to manage.

## Price

Free for 3 months with 3 computers and 5,000 AI actions per month, no card. Then free forever with 1 computer, 1,000 actions per month and direct remote control. Paid plans include unlimited AI actions for normal use under the [terms of sale](https://www.steerlatch.com/cgv); relay-based remote-control hours are a separate allowance. Standard includes 3 computers and 50 relay hours/month (€12.99/month, tax included); Plus includes 10 computers and 100 relay hours/month (€19.99/month, tax included); Team includes 5 computers and 100 relay hours/month per seat (€25/seat/month excluding tax, minimum 3 seats). [See the current plans](https://www.steerlatch.com/en/#pricing).

## Questions

**Is this the source code?** No. This repository holds the public guide, the examples and the registry file. The hosted service and its agent are proprietary. You do not need to clone anything.

**Do I need SSH or a VPN?** No. SSH stays a good choice for a server you already manage. SteerLatch helps for a workstation, a Windows PC, or when you want an access you can cut off in one move.

**Does it work without a paid AI plan?** Yes, with the free plans of ChatGPT, Claude and Grok, and with Muse. Your AI provider has its own limits.

**Where is it listed?** [Official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=steerlatch) as `com.steerlatch/steerlatch`, [Glama](https://glama.ai/mcp/connectors/com.steerlatch/steerlatch), [mcp.tc](https://mcp.tc/i/steerlatch).

## Help and security

Write to contact@steerlatch.com or open an issue. Never post a password, a token, a private file or a full screenshot in a public issue.

Documentation and examples: MIT licence. Published by CEM TECH CONSEIL, France.
