# SteerLatch — MCP directory launch guide

**Name:** SteerLatch  
**Category:** Productivity / Developer Tools / Computer Use  
**Type:** Remote MCP server (Streamable HTTP, OAuth 2.0)  
**Official MCP Registry:** `com.steerlatch/steerlatch` version `0.1.3`  
**MCP Endpoint:** `https://app.steerlatch.com/mcp`  
**Home:** https://www.steerlatch.com/  
**Public Documentation:** https://github.com/mimzyflow/steerlatch-mcp  
**Icon:** https://www.steerlatch.com/favicon.svg

## Summary

SteerLatch lets compatible AI assistants interact with Macs, Windows PCs and Linux computers that the account owner has expressly paired and authorized. It supports authorized files, terminal, and desktop operations, while respecting the permissions and STOP/revocation controls of the paired computer.

## Connection steps

1. Visit https://www.steerlatch.com/ and install the approved computer agent.
2. Sign in, pair the Mac or Windows device you own or are authorized to control, and review its local permissions.
3. In an MCP client supporting remote **Streamable HTTP**, add `https://app.steerlatch.com/mcp`.
4. Complete the SteerLatch OAuth authorization flow for the correct account. The advertised scope is `mcp.control`.
5. Select the authorized device and review permissions before running commands. Use STOP and revoke to end future access.

## Short description

Remote MCP access to owner-authorized Mac and Windows computers, with explicit consent and STOP/revocation controls.

## Use cases

- Retrieve files from a computer you already own and have paired.
- Inspect permitted processes or run authorized terminal commands.
- Automate local desktop tasks with owner-controlled permissions.
- Switch between separately authorized computers.

## Security and privacy

No shared API key, unauthenticated remote desktop, publicly exposed computer, or pre-authorized operation is implied. Authentication uses the hosted SteerLatch OAuth flow; all device permissions must be granted by the authorized owner. Do not copy OAuth tokens into public comments or directory forms.

## Directory reviewer notes

This is **a hosted remote server**, not an npm executable or Docker image. The GitHub repository contains publicly distributable integration documentation and metadata only, not the proprietary application source. The remote URL, identity, version and transport match the official MCP Registry record. The public listing is free to reference, but SteerLatch may offer commercial plans to users; see its website for current pricing.
