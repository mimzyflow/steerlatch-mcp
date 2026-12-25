# Codex on another computer, with SteerLatch

Codex runs commands on the machine where it is open. SteerLatch lets it also read files, run commands and use the screen of your other Macs, Windows PCs and Linux computers, within the access you choose.

**Checked on 25 December 2026** with Codex CLI 0.166: the command below adds the server and opens the SteerLatch sign-in page. We have not published a full test of a project with Codex yet.

## Set up

1. On the computer you want to reach, install the SteerLatch agent from your [free account](https://app.steerlatch.com/?lang=en#signup).
2. On the computer where you use Codex, run:

   ```bash
   codex mcp add steerlatch --url https://app.steerlatch.com/mcp
   ```

3. Your browser opens. Sign in, choose the access level (full, read-only or custom) and click **Allow**.

If the browser did not open, or to sign in again later: `codex mcp login steerlatch`. To see the state of the connection: `codex mcp list`.

The same connection can be written by hand in `~/.codex/config.toml`:

```toml
[mcp_servers.steerlatch]
url = "https://app.steerlatch.com/mcp"
```

## First request

> With SteerLatch, list my computers and tell me which ones are switched on. Do not run anything.

Then name the computer in each request: "On the office PC, find the last invoice in Documents and give me its total."

## Remove it

```bash
codex mcp remove steerlatch
```

Then remove Codex under **My AIs** in your SteerLatch account: this ends its access on the server side too.

[Back to the guide](../README.md)
