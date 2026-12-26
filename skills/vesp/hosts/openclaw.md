# OpenClaw

- Start agents with `sessions_spawn`, the prompt or brief as `task`, and the project
  folder as `cwd`. `visible: true` makes an ordinary session the user can open and type
  in; without it, a hidden sub-agent.
- Five at once by default (`agents.defaults.subagents.maxChildrenPerAgent`).
- **Models:** `model` and `thinking` are optional.
- `sessions_yield` ends your turn until something wakes you.

## Swarm

- Leave `visible` off. Add this line to each member's prompt: "Run every `wait` with
  `awaitResults: true`." Without it, OpenClaw returns after ten seconds while the
  `wait` is still running, and the member thinks it is over.
- Run `BOARD wait --as lead --seconds 1500` as an ordinary command. OpenClaw moves it
  to the background and wakes you when it ends, so end your turn with `sessions_yield`.
- OpenClaw has a "swarm" setting of its own. It collects answers from many agents, but
  they can't talk to each other. This mode doesn't use it.

## Bot

Run once on 2026.12.20, with two bots.

- **Start** each bot with `visible: true`, the bot's name as `label`, and the same
  `group` for all.
- A bot's address is the `childSessionKey` you get back, so the first bot can't have
  the second one's in its brief. Send it with `sessions_send` once both exist.
- **Message** with `sessions_send` (`sessionKey`, `message`). It wakes an idle session.
- You are told when a bot ends its first turn. For later turns, add to the brief: "When
  you are done or stuck, send your report to the lead with `sessions_send`."
- **Checking what the user typed in a session:** `sessions_history` with its
  `sessionKey`.
- **Opening one:** the sidebar of the OpenClaw app or browser page.

## Teamwork

- **Managed** if a sub-agent can start its own; if unsure, start managed and let the
  manager answer `NO-NESTING`. Leave `visible` off.
- **Timer:** run `TEAM watch` as a background command with `timeoutSeconds: 0`, then end
  your turn with `sessions_yield`. Not tried.
