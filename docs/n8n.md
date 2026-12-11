# n8n: use SteerLatch with the **built-in MCP Client**

**Status: tested workflow JSON structure, NOT yet tested using a linked production n8n account.**

**No npm package or custom community node is required.** In n8n, use the existing **MCP Client** node (type `@n8n/n8n-nodes-langchain.mcpClient`, version 1.1) with **MCP OAuth2** authentication and **HTTP Streamable** transport.

## Import the free example

Download [Read My Authorized Computers](../workflows/n8n-list-computers.json) and use n8n's **Import from File** option. The workflow is **inactive** and starts with a **Manual Trigger**. It contains no tokens, passwords or computer IDs and makes only the MCP `operatorlane_list_devices` read-only request.

## One-time setup

1. Install the authorized SteerLatch computer agent and pair only your own/authorized computer via https://www.steerlatch.com/.
2. In your n8n instance, open the imported **SteerLatch - List Paired Computers** node.
3. Keep the **MCP Endpoint URL** as `https://app.steerlatch.com/mcp`, transport **HTTP Streamable**, and authentication **MCP OAuth2**.
4. Create an **MCP OAuth2 API** credential and set **Resource URL** to `https://app.steerlatch.com/mcp` (or use automatic discovery if the n8n version supports it). n8n's MCP OAuth2 credential also supports **Register Client Automatically**. This follows the official SteerLatch OAuth server's metadata discovery, using scope `mcp.control`.
5. Authorize the **right SteerLatch account** interactively, approve the client, and select the appropriate paired computer. Do not copy any access token into a workflow or Git repository.
6. Confirm the node's Tool selection is `operatorlane_list_devices` and its JSON input is `{}`. Execute the workflow manually to list authorized computers. Stop or revoke at any time using SteerLatch.

The n8n version and network path must support remote MCP OAuth2 and allow outbound HTTPS to `app.steerlatch.com`. This recipe uses the same service as official registry identity `com.steerlatch/steerlatch` (v0.1.0), rather than running a shadow local server.

## Validation and limitations

- Source-checked against the current upstream n8n MCP Client and MCP OAuth2 credential definitions at https://github.com/n8n-io/n8n/tree/master/packages/@n8n/nodes-langchain/nodes/mcp.
- SteerLatch's protected-resource metadata advertises resource `https://app.steerlatch.com/mcp` and scope `mcp.control`; authorization-server metadata advertises authorization-code PKCE, token endpoint and client-registration endpoint.
- Static workflow JSON, UUIDs, node parameters and absence of secrets checked. **End-to-end interactive OAuth login and workflow execution have NOT been tested on the owner's n8n instance.** n8n versions can vary; if the JSON import warns about version incompatibility, manually configure the built-in MCP Client instead.
- This example intentionally lists authorized computers only. Do not add a terminal, mouse, filesystem-write, or other sensitive operation without explicit owner approval, review of scopes and local device permissions.

## Why not `n8n-nodes-steerlatch` on npm?

A limited custom community-node prototype compiled and passed four mocked tests, but **n8n's official node linter rejects packages that merely proxy an MCP JSON-RPC endpoint**, since MCP Client is built in. Publishing such a duplicate to npm or claiming Creator Portal verification would be misleading. The native MCP Client is a lower-maintenance, safer installation path. A separate verified n8n node would require a genuine SteerLatch REST API integration rather than another MCP transport implementation.
