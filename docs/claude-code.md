# Claude Code on another computer, with SteerLatch

Claude Code works on the machine where you opened it. With SteerLatch it also acts on your other computers: a Linux server, a Windows PC, the Mac at the office. Your project stays in view, and every answer says which computer the action ran on.

**Tested on 25 December 2026** with Claude Code on a Mac and a Linux server. [Read the test](https://www.steerlatch.com/en/news/claude-code-another-computer-mac-linux/).

## Set up

1. On the computer you want to reach, install the SteerLatch agent from your [free account](https://app.steerlatch.com/?lang=en#signup).
2. On the computer where you use Claude Code, run:

   ```bash
   claude mcp add --transport http --scope user steerlatch https://app.steerlatch.com/mcp
   ```

3. In Claude Code, type `/mcp`, choose **steerlatch** and sign in. Choose the access level: full, read-only or custom.

`--scope user` makes SteerLatch available in all your projects. Without it, it only works in the folder where you ran the command.

## Requests that work

- "With SteerLatch, list my computers and tell me which ones are switched on."
- "Copy this folder to my Linux computer, into a new test folder. Run the tests there and compare with the result here."
- "Read the last 100 lines of the application log on the server and explain the first error. Do not change anything."

When several computers are switched on, give the name shown in SteerLatch.

## Good to know

- A command that ends within a few seconds comes back in a single action. A longer one goes on, and Claude Code reads its output afterwards.
- Read-only access is enough to read logs or compare versions.
- STOP, on the computer or on your phone, blocks every new action.

## Remove it

```bash
claude mcp remove steerlatch --scope user
```

Then remove Claude Code under **My AIs** in your SteerLatch account: this ends its access on the server side too.

[Back to the guide](../README.md)
