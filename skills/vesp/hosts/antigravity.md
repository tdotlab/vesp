# Antigravity

- Sub-agents can nest 10 layers in the app. The terminal's default is 5 since 1.6.4.
- Its sandbox can block writes to `.git` and some commands, so expect uncommitted work.

## Swarm

Antigravity has its own `/swarm`, which this mode copies, so suggest that. Vesp's works
there too: start members with its sub-agent tool, then run `BOARD wait --as lead`
yourself, again and again.

## Teamwork

- **Managed.** Use the ordinary sub-agent tool. Don't start its built-in `/teamwork`.
- **Models:** a sub-agent definition can use `inherit`, `flash` or `pro`. Offer those if
  your tools let you set them; otherwise everything inherits. Effort can't be set per
  agent.
- **Sentinel:** all three choices.
- **Progress:** if the manager has a tool for messaging the agent that started it or the
  main one, use that. Otherwise use the file.

## Bot

One unfinished run in the 1.6.4 terminal. The rest is from its tool descriptions and
Google's docs, December 2026. Bots are sub-agents, and here the user can open one's
conversation and type to it, even after it has finished. Don't use its `swarm` tool.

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
