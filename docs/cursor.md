# Cursor and your other computers, with SteerLatch

Cursor edits the project open on your machine. SteerLatch gives its agent access to your other computers too: run the tests on a Linux server, read a log on a Windows PC, check a result on the screen of another Mac.

## Set up

1. On the computer you want to reach, install the SteerLatch agent from your [free account](https://app.steerlatch.com/?lang=en#signup).
2. On the computer where you use Cursor, open the prefilled link and confirm in Cursor:

   [![Add to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=steerlatch&config=eyJ1cmwiOiJodHRwczovL2FwcC5zdGVlcmxhdGNoLmNvbS9tY3AifQ%3D%3D)

3. Sign in to SteerLatch when Cursor asks, choose the access level (full, read-only or custom) and click **Allow**.

Or add it by hand in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "steerlatch": { "url": "https://app.steerlatch.com/mcp" }
  }
}
```

**What we checked on 25 December 2026:** the link opens Cursor 3.28 on a Mac. We have not seen the confirmation window ourselves on this version.

## First request

> With SteerLatch, list my computers and tell me which ones are switched on. Do not change anything.

## Remove it

Delete the `steerlatch` entry in the MCP settings of Cursor, then remove Cursor under **My AIs** in your SteerLatch account.

[Back to the guide](../README.md)
