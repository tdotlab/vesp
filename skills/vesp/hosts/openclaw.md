# OpenClaw

- Start members with `sessions_spawn`, the prompt in `task`, plus this line: "Run
  every `wait` with `awaitResults: true`." Without it, OpenClaw returns after ten
  seconds while the `wait` is still running, and the member thinks it is over.
- Leave `visible` off. Set `cwd` to the project folder.
- Run `BOARD wait --as lead --seconds 1500` as an ordinary command. OpenClaw moves
  it to the background and wakes you when it ends, so end your turn with
  `sessions_yield`.
- Five members at once by default (`agents.defaults.subagents.maxChildrenPerAgent`).
- **Models:** `model` and `thinking`, if the user asks.
- OpenClaw has a "swarm" setting of its own. It collects answers from many agents,
  but they can't talk to each other. This skill doesn't use it.
