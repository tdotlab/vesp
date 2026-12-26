# Muse

- Start sub-agents with `subagent.spawn`, the whole brief in `message`. It returns at
  once and results arrive later. Don't add a monitor or schedule to wait for them.
- Agents nest two levels below you. The lowest level has no spawn tool.
- **Assume sub-agents can see your conversation.** They also get your standing memory
  and identity files. Keep your opinion of the work out of the chat, and out of memory,
  until a checker has given its own. A checker here isn't blind, so say in your final
  report that it could see the conversation.
- **A safety check can stop the run until the user clicks,** more than once. Don't
  promise it will finish unattended.
- **Models:** can't be set. Everything runs on Muse's main model.
- Sub-agents share a small VM. Run two or three at most.
- Keep the project in the persistent workspace, not a temp folder.

## Swarm

- Run `BOARD wait --as lead` yourself, again and again, until the job is done.
- If a safety check stops you acting on something the board printed, ask the user.

## Teamwork

- **Managed:** manager, then workers and checkers. A manager must wait for every result
  before it replies; tell it so in its brief.
- **Sentinel:** this session or none. Two levels aren't enough for a separate one.
- **Timer:** if you have a schedule tool, set it for the chosen interval to run
  `TEAM watch --once`, and remove it at the end. Not tried here.
- Default to light and one checker, and run workers one at a time.
- Keep builders' reports out of the chat where you can.

## Bot

Bots are side chats, which the user can open and type in. Don't use `subagent.spawn`
for them: the user can't type to a sub-agent. Run twice with two bots on Spark 1.3.

- **Start:** make every chat first with `chat.create`, `context_mode: "fresh"` and the
  bot's name. Add the project to the name (`docs - myapp`), since old chats stay in the
  list. That starts nothing, but gives you all the `chat_id`s to put in the briefs.
  Yours is in your runtime context. Then send each brief with `chat.send_message`,
  which starts the bot's turn.
- **The user can't see what you send.** Save each brief as a file in the workspace,
  outside the project, and tell the user where. Add to every brief: "Start by posting
  your job, your files and who else is on the team in this chat, for the user."
- **Messages:** bots use `chat.send_message` with the other's `chat_id`, and it wakes
  an idle one. "Accepted" doesn't prove it arrived.
- **You are not told when a bot stops.** Add to every brief: "Before you end a turn as
  DONE or STUCK, send your report to the lead with `chat.send_message`." That wakes
  you, so don't poll.
- **If a bot has gone quiet,** or the user asks how it's going, call
  `chat.read_messages` once with `include_live_work: true`. It shows whether that chat
  still has work running. If it doesn't and no report came, message the bot, or tell
  the user it's stuck.
- **Checking what the user typed in a bot:** `chat.read_messages`. `Speaker: user` is
  the user. `Speaker: developer`, with a `[BACKGROUND MESSAGE HANDOFF]` header, is
  another agent.
- Two bots is plenty. Offer `chat.archive` at the end. Never use `chat.delete`.
