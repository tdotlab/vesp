# Any other host

Go by the tools you have.

## Swarm

Any tool that starts sub-agents which can run commands at the same time will do. If
they can only run one after another, it still works but saves no time: tell the user.

## Teamwork

- Any tool that starts an agent with a fresh context will do. If you can't tell whether
  sub-agents can start their own, start managed: the manager answers `NO-NESTING`.
- **Timer:** if a background command can wake you, run `TEAM watch` that way. If you
  have a scheduler, run `TEAM watch --once` on it. Otherwise say there is no timer.

## Bot

It needs three things: starting an agent the user can open, sending a message to a
running one, and knowing when one stops. If the last is missing, bots must message you.
If messages are missing, you carry each one yourself. If you can't read a bot's session,
ask the user before acting on what a bot says they asked. If the user can't open the
agents, Bot adds nothing: say so and use another mode.
