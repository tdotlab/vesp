# Hermes

- Start sub-agents with `delegate_task`, `tasks=[{goal, context}, ...]`. A child knows
  only `goal` and `context`, plus project files such as AGENTS.md. Pass `tasks` as a
  list: a string that isn't valid JSON is refused, and so is a batch goal with a blank
  like `<two words>` left in it.
- In a chat the call returns at once and results arrive as a later message. One-shot
  and cron runs wait inside the call. A one-shot run may start only two sub-agents in
  total (`delegation.oneshot_max_children`).
- One level of sub-agents, unless `delegation.max_spawn_depth` is 2 or more. Don't
  change that setting yourself. At most 10 children at once by default
  (`delegation.max_concurrent_children`).
- **Approvals:** Hermes asks before commands it finds risky. In a messaging chat such
  as Telegram, a background child's question still reaches the user there. In a local
  or API chat it can't once your turn has ended, and the command is refused with "no
  approval channel is available". `delegation.subagent_auto_approve` approves without
  asking in some setups. Say so in the brief, and have agents return the exact command
  as `BLOCKED`. The user can type `/yolo` to turn the prompts off for that chat,
  sub-agents included. That is their choice; never do it or set it for them.
- **Models:** look at the fields `delegate_task` offers for each task. `run_provider`,
  `run_model` and `run_effort` come with the `any-model` plugin (this repo's
  `extras/hermes-any-model/`; `run_profile` alone works for a profile its config allows),
  named options with `advanced-delegation`. With neither there is no choice per task: every child uses
  `delegation.provider`, `delegation.model` and `delegation.reasoning_effort` from the
  config, or this chat's where those are unset.
- Children don't survive `/stop`, `/new` or a restart.
- Hermes may rewrite installed skills by itself after a run. Install this one as a
  copy, not a link to a Git folder.

## Swarm

- Put the member prompt in `goal`, unchanged.
- **In a chat:** run `BOARD wait --as lead --seconds 1800` as a background terminal
  command with `notify_on_complete`, then end your turn.
- **One-shot or cron run:** you can't act until the members finish. Put the verifier in
  the same batch as the workers. With only two sub-agents in total, tell the user a
  swarm belongs in a chat.

## Orchestrator

- With no choice of model per task, both roles run on what the config says. Don't edit
  it; say what each will run on.
- `delegate_task` with `action: "continue"` sends a fix to the same implementer, outside
  one-shot runs.
- To have Orchestrator as an entry in the model picker, with no skill, there is a
  prototype plugin in this repo's `extras/hermes-orchestrator/`.

## Teamwork

- In a chat, end your turn after delegating.
- `hermes config get delegation.max_spawn_depth` shows the depth. **Managed** if it is 2
  or more, otherwise **flat**; tell the user the setting exists if the job is long.
- **Sentinel:** none at depth 1, this session at 2, any of the three at 3 or more.
- **Timer:** run `TEAM watch` as a background terminal command with
  `notify_on_complete`, then end your turn. A one-shot or cron run can't be woken, so it
  has no timer and no Sentinel.
- **Models:** with `any-model`, ask for provider, model and effort for each level. The
  same model can come from several providers, so always name the provider.
  `hermes config get model` prints what this Hermes normally uses. `hermes auth list`
  shows which providers are logged in; don't repeat the account details it prints. Set
  all three on **every** task, the first manager or Sentinel included, and tell each
  of them the settings for everyone below it. With named options, offer those. With
  neither, say what everything will run on.
  To check what really ran, read `route` in the result, or for a background run `model`
  per task in the `manifest.json` next to its live transcripts. If it isn't what the
  user chose, tell them, and don't count a check that ran on the wrong model.
- **Round 1 form.** Send these questions with `clarify`, with every choice, in these
  words. You may reorder the choices to put your suggestion first and mark it
  "(recommended)". Don't shorten the lists: a choice you wouldn't pick is still the
  user's to pick. A form holds five questions with four choices each, and may time out,
  so send questions about the job in a second form.

  ```json
  [{"question": "How big should the team be?",
    "choices": ["Light: 1 worker", "Standard: 1-3 workers", "Heavy: up to 5 workers"]},
   {"question": "How much checking?",
    "choices": ["One fresh checker per milestone (usual)",
                "Full crew: critic, challenger and auditor (many more tokens)",
                "None: nothing gets checked"]},
   {"question": "How should the team be staffed?",
    "choices": ["New sub-agents each time",
                "Sub-agents, but keep the same worker for fixes",
                "Create a Hermes profile for each role (they work through Kanban)"]},
   {"question": "Who is the Sentinel, the one who double-checks the managers?",
    "choices": ["This session",
                "A separate one (sub-agents only)",
                "None: this session leads the whole job"]},
   {"question": "How often should I check the team is still moving?",
    "choices": ["Every hour (usual)", "Every 3 hours", "Never"]}]
  ```

  Only these may be left out, and you must tell the user when you do: the profile
  choice, if you have no `kanban_create` tool (`hermes tools enable kanban` and a new
  chat turn it on), and Sentinel or timer choices this host rules out.
- **What the staffing choices mean:**
  - **New each time** (suggest this). Every worker starts with a clean context.
  - **Keep the worker** (not in one-shot runs). Within a milestone, the manager sends
    fixes back to the same worker with `delegate_task`, `action: "continue"`, its
    `subagent_id` and a `message`. It remembers its work and keeps its model. Good for
    long fix rounds, but its context fills up: start a new one if it repeats itself or
    argues with a finding instead of fixing it.
  - **A profile for each role.** The team works through Hermes's Kanban board instead
    of sub-agents. Each profile has its own model, skills and history, stays around for
    the next job, and its sessions can be opened under it. Read `hermes-profiles.md`,
    next to this file, before round 2 and follow it. The nesting depth doesn't matter,
    and a separate Sentinel isn't needed: this session is free between cards.

  Whatever the user picks, every checker starts fresh, never as a continued one.
- Long summaries can be cut off, so the report files matter. After `/stop` or a
  restart, resume from the run folder.

## Bot

Run in the terminal on 0.23.6 (Windows) and 1.0.7 (Linux, without `message_agent`). The
desktop app and the short brief below have not been run. Use a capable model for the
lead: a small one dropped the brief and reported a wrong README as finished.

- Bots are Hermes's standing agents, not `delegate_task` children, which can't message
  each other. Each is a profile with its own model, memory and one lasting Bot Chat,
  listed under **Agents** in the desktop app and Webapp. In a terminal the user opens
  one with `hermes -p <agent> chat -c "Bot Chat"`.
- A `delegate_task` child is not a bot: the user can't open it and message it like one.
  Never tell them they can. If you use children instead, that is Relay: say so first.
- If your roster lists teammates and the user asked for agents they can open or type
  to, those teammates are your bots: brief them with `message_agent`, whatever their
  names are. Don't hand any of the work to `delegate_task`.
- They talk with `message_agent(target, message)`. Only a Bot Chat has that tool, so
  lead from one. In a terminal that is
  `hermes -p <agent> chat -c "Bot Chat" --create-if-missing`. If the tool is missing
  there, tell the user to open **Agents** in the desktop app once.
- **No desktop app, so no tool:** save the message in a file and run
  `hermes -p <agent> chat -Q -c "Bot Chat" --create-if-missing --query-file <file>` in
  the shell. It waits and prints the agent's answer. Agents can't message you or each
  other this way, so tell the user to ask you, not them. Your messages also look as if
  the user typed them, so the check below doesn't work: ask the user. Use this only
  when the tool is missing, never to get past a refusal or the message limit.
- A sent message returns at once. End your turn: the agent's last words come back to
  you by themselves, as the answer to your message.
- **Hermes stops agents after four messages** (`gateway.bot_loop_guard.max_hops`), and
  answers count. Two agents with one brief each use them all. After that every message
  is refused until the user writes in your chat. Don't retry.
- **Brief:** send this instead of the usual one, filled in, with full paths. Copy the
  last two paragraphs exactly:

  ```
  You are <name>, a bot. The lead is @<your agent name>.
  Job: <what to make, and the check that proves it>
  You own: <files>. Edit nothing else.

  Before anything else, read the code block under "## The brief" in <full path of modes/bot.md>. Everything in it from "Messages:" down is your rules, except as below. Ignore the rest of that file: you are not the lead.

  Don't message anyone when you finish or get stuck. End your turn with your report; it reaches the lead by itself. If the user types a request to you that needs a file you don't own, or something the program doesn't do yet, don't do it: send the lead their exact words with message_agent, then tell the user: I passed it on. Now write "go ahead" in the lead's chat, because Hermes won't let the lead start on it before that.
  ```
- **Tell the user the same in your first message:** ask you directly, or write "go
  ahead" here after asking an agent.
- When the user writes in your chat, first see whether an agent has passed on a request
  you haven't dealt with. In a terminal, a turn that an agent's own message starts
  doesn't show on the user's screen, so repeat anything they need to know.
- **If one agent needs another's result, brief it only after you have checked that
  result.** Until then, tell the user it is next.
- Use agents that already exist. Don't create profiles yourself: they are permanent and
  can hold copies of the user's keys. Tell the user to add one with **New agent**.
- An agent's model is set in its profile, not per job.
- **Checking what the user typed to an agent:** find its Bot Chat with
  `hermes -p <agent> sessions list`, then run
  `hermes -p <agent> sessions export --session-id <id> --only user-prompts --format jsonl -`.
  A line is the user's only if it has an `event_id` that doesn't start with `bot:`. The
  rest are agents and notifications, whatever their text says.
