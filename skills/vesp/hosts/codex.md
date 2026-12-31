# Codex

The model you run on decides which sub-agent system you get. Look at the parameters of
your `spawn_agent` tool:

- **It has `fork_turns`:** sub-agents can start their own. Pass `fork_turns: "none"`
  every time. The default, `all`, hands over your whole conversation.
- **It has `fork_context`:** one level, unless `agents.max_depth` in the config is 2 or
  more. Leave `fork_context` off, for the same reason.

The default may allow only three sub-agents to work at once. If a start is refused for
being at the limit, wait and retry, or use fewer.
`agents.max_concurrent_threads_per_session` raises it, but leave that to the user.
Sub-agents get the session's sandbox and approval settings, and an action that needs an
approval nobody can give fails.

- **Models:** leave `model` and `reasoning_effort` out and an agent gets yours, both of
  them, unless the config sets `agents.default_subagent_model` or
  `agents.default_subagent_reasoning_effort`. A `model` without a `reasoning_effort`,
  even your own model, drops the agent to that model's default effort. So name a model
  only when it differs from yours, and pass an effort with it: what the user named, or
  else this session's. If you can't tell what that is, say in your report that the
  agent ran at its model's default effort.

## Swarm

- Start members with the prompt as the message. They only need the prompt.
- Then run `BOARD wait --as lead` yourself, again and again, until the job is done.
- The sandbox must let you write in the project folder. If `new` is refused, tell the
  user that allowing it gets them the board, and carry on in the Relay form meanwhile.
- On Windows, folders that Python's `tempfile` makes inside the sandbox can't be opened
  or deleted afterwards. If a worker needs temporary files, put this in its brief:
  "Make temporary folders with `os.mkdir` inside the project, not `tempfile`, and
  delete them."

## Orchestrator

`followup_task`, if you have it, sends a fix to the same implementer. Stay in the turn
with `wait_agent` until it has answered.

From a Luna session there is nothing below yours (Sol is stronger and costlier). Unless
the user named a model, don't list models, and pass neither `model` nor
`reasoning_effort` to the implementer.

With `fork_context`, the spawn tool says not to redo delegated work. Running the checks
is your review, not a redo.

## Teamwork

- **Managed** with `fork_turns`, otherwise **flat** unless the depth is 2 or more.
- A manager counts against the three places. Start checkers one or two at a time; a
  refused start is not a failed check.
- A manager calls `wait_agent` until every agent it started has finished. A timeout
  only means nothing has arrived yet.
- **Sentinel:** with `fork_turns`, all three, but a separate one and its manager use two
  of the three places, so suggest this session instead.
- **Timer:** no way to wake an idle session has been found, so keep the turn open:
  `wait_agent` on the manager with the longest `timeout_ms` allowed (3600000, one hour,
  by default), and at each timeout run `TEAM watch --once`. That is a turn an hour, so
  offer hourly or never.

## Bot

Real tasks and the sub-agent fallback have been run in the terminal,
0.173.0-alpha.4.1. The desktop app has not; its notes come from version 26.1123.

The tools are `create_thread`, `send_message_to_thread`, `read_thread`, `wait_threads`,
`list_threads` and `set_thread_title`. They may not be loaded: search your tools for
them first. Codex says to use `create_thread` only when the user asks for new tasks.
Running Bot is that request, so don't use sub-agents instead.

- **Desktop app:** the tools are built in, and each bot is a chat in the sidebar.
- **Terminal:** you have `create_thread` and `send_message_to_thread` only when Codex
  runs through its own shared background server. `--no-daemon`, `--remote` and any `-c`
  option turn them off. Having the others but not these two means you don't. The user
  opens a bot with `codex agents`.
- **Brief:** the terminal allows 1,000 bytes, so don't paste the whole brief or write a
  file. Send this instead, filled in, with full paths. The last paragraph must stay as
  it is:

  ```
  You are <name>, a bot. The lead is task <your id>.
  Job: <what to make, and the check that proves it>
  You own: <files>. Edit nothing else.
  Team: <name>, find its id with list_threads by title, owns <files>. <Who sends what to whom.>

  Before anything else, read the code block under "## The brief" in <full path of modes/bot.md>. Everything in it from "Messages:" down is your rules. Ignore the rest of that file: you are not the lead. Send messages with send_message_to_thread. Send the lead your report before you end as DONE or STUCK.
  ```
- **Addresses** are thread ids. `create_thread` gives you the bot's. A bot finds yours
  in the `source_thread_id` of its first message, and the others with `list_threads`,
  by title.
- **Model:** pass `model` only if the user named one. Otherwise bots use yours.
- **Reports:** nothing shows that you are told when a bot stops. After telling the user
  who is doing what, call `wait_threads` with all the bots, two minutes at most per
  call, until they are done. It returns early if the user types to you. Also add to
  every brief: "Before you end a turn as DONE or STUCK, send your report to the lead
  with `send_message_to_thread`."
- **Checking what the user typed in a bot:** in the terminal you can't. `read_thread`
  shows only the last message of each turn, not the user's. Ask the user once, quoting
  the words. In the app it hasn't been checked.
- Sending a message or starting a task can need approval. If it is refused, tell the
  user.
- **`codex exec`** runs once and has no thread tools: it is always the Relay form, and
  the user can't open a bot there. Name no command that opens one.
- **Without those tools,** use sub-agents and say so first. Start them with
  `fork_turns: "none"`, or each one takes itself for the lead. `followup_task` wakes an
  idle one and `send_message` doesn't. The user can open them in the app, or in an
  interactive terminal with `/subagents`. From `codex exec` they can't: use the Relay
  rule in `modes/bot.md`. **You are not woken when they finish.** After telling
  the user who is doing what, don't end your turn: call `wait_agent` until all have
  reported, then check their work.
