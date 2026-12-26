# OpenCode

- Sub-agents nest two deep by default since 2.6.0 (`experimental.subagent_depth`).
  Before that, one.

## Swarm

Start members with its sub-agent tool, then run `BOARD wait --as lead` yourself, again
and again, until the job is done.

## Bot

Run once on 2.6.7, with two bots. Older versions, and OpenCode 1, may not have these
tools.

- In Code Mode, `opencode.session.create` makes an independent session with a `title`,
  `directory`, `agent`, `model` (`provider/model#effort`) and first `prompt`.
  `opencode.session.prompt` messages one by `sessionID`.
- `agent` can be a saved agent, unless it is a sub-agent-only one.
- **You may not be told when a session stops.** Add to the brief: "When you are done or
  stuck, send your report to the lead with `opencode.session.prompt`."
- OpenCode tells the receiver not to reply unless asked. When you want an answer, say
  so, and give the session id to send it to.
- The user can follow along in a browser or the OpenCode app with `opencode pair`.
- Its `subagent` tool is the fallback: children report to you by themselves, but can't
  start or continue each other.
- **Checking what the user typed in a session:** run `opencode session export <its id>`
  in the shell. If `opencode` isn't found, try `~/.opencode/bin/opencode`. In the
  output, a `user` message with `metadata.sessionOrigin` came from another session. One
  without it is the user's. If the command doesn't work, ask the user. Never read
  OpenCode's own database or files for this.

## Teamwork

- **Managed** where sub-agents nest two deep, with this session as Sentinel.
- **Timer:** no way to wake a session is known here. Say so, or use the computer's own
  scheduler as `teamwork-sentinel.md` describes. Not tried.
