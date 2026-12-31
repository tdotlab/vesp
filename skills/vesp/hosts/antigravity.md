# Antigravity

- Sub-agents can nest 10 layers in the app. The terminal's default is 5 since 1.6.4.
- One cloud run stopped nesting at 10 and ran 12 sub-agents at once. On a free account it
  spent its whole quota just after starting them, so say that with any estimate.
- Its sandbox can block writes to `.git` and some commands, so expect uncommitted work.
- Terminal 1.6.4, by one run's own report, waits at most 10 seconds on a foreground
  command. Don't sit waiting on one, `BOARD wait` or `TEAM watch` included: end your turn
  where results will wake you, or check again.
- **Models:** a sub-agent definition can use `inherit`, `flash` or `pro`. Offer those if
  your tools let you set them; otherwise everything inherits. Effort can't be set per
  agent.

## Swarm

Antigravity has its own `/swarm`, which this mode copies, so suggest that. Vesp's works
there too: start members with its sub-agent tool, then run `BOARD wait --as lead`
yourself, again and again.

## Orchestrator

`send_message`, with the id `invoke_subagent` gave you, sends a fix to the same
implementer.

## Teamwork

- **Managed.** Use the ordinary sub-agent tool. Don't start its built-in `/teamwork`.
- **Sentinel:** all three choices. A manager must have every result before it replies.
- **Timer:** use the `schedule` tool: a recurring one at the chosen interval, whose
  prompt is to run `TEAM watch --once`. Cancel it when the run ends. It lasts only while
  the app or terminal session stays open.

## Bot

One unfinished run in the 1.6.4 terminal. The rest is from its tool descriptions and
Google's docs, December 2026. Bots are sub-agents, and here the user can open one's
conversation and type to it, even after it has finished. Not in a remote conversation,
and not once it is killed: in a remote one, say so before starting. Don't use its
`swarm` tool.

- **Start** each bot with `invoke_subagent`. `Role` is its name and `Prompt` is the
  whole brief. It returns a `conversationId`.
- **Addresses** are those ids. You get one only after starting a bot, so start them
  all, then use `send_message` to give each bot the others' ids. Say so in the brief.
- **Messages:** `send_message` with `Recipient` and `Message`. It wakes an idle bot.
- **You are told when a bot finishes or is blocked,** so end your turn and don't poll.
- **How the user talks to a bot:** in the app, click it in the conversation or in the
  Subagents list. In the terminal, type `@name message`, or `/agents` to open it. Tell
  them the exact name to use.
- **Checking what the user typed in a bot:** no way has been checked. Ask the user.
- **Model:** leave `Model` out unless the user named one.
- `manage_subagents` with `kill` ends a bot for good. Never use it without a yes.
