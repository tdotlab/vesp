# Claude Code and the Claude desktop app

- Start sub-agents with the `Agent` tool. Put independent ones in one message so they
  run in parallel. Results come back on their own; don't poll.
- Sub-agents can start their own, three layers deep by default.
  `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes that, and some hosted sessions set it
  to 1.
- **Models:** the `Agent` tool's `model` (`haiku`, `sonnet`, `opus`, `fable`) and
  `effort` (`low` to `max`; needs a recent version). Without them a sub-agent uses the
  model of whoever started it.
- To send more work to a sub-agent you already started, use `SendMessage`, if you have it.

## Swarm

- Start members as `general-purpose`, in the background, all in one message. Don't use
  `Explore`: it may not be able to run the board.
- Run `BOARD wait --as lead --seconds 1800` as a background command. You are woken when
  it returns, so end your turn and the user can keep talking to you. Then read that
  command's output file: the posts are in it.
- On Windows, `python` can hang in the Bash tool. Use the PowerShell tool for `new`.
  After that, use the exact command it prints.

## Teamwork

- **Managed.** If the spawn depth is 1, run flat.
- Use `general-purpose` for managers. A manager should run its sub-agents in the
  foreground where the `Agent` tool allows it, so it can't finish before they do.
- `Explore` suits explorers. Use `general-purpose` for everyone else, because checkers
  must write files and run commands. Don't use `fork` for a checker: it inherits your
  conversation, which defeats the point.
- A manager must pass the model and effort for its workers and checkers. Don't suggest
  a weaker model for checkers than for workers.
- **Sentinel:** all three choices. A separate one uses all three default layers, so it
  needs the depth at 3 or more.
- **Timer:** run `TEAM watch` as a background command and end your turn. On your own
  computer it has no time limit. In a cloud or `-p` session it is cut off (two hours at
  most), so add `--max 110`, ask for that `timeout`, and run it again when it returns.
  If it can't run, use `CronCreate` with `TEAM watch --once`. Both need the session
  left open.

## Orchestrator

- Give the implementer `model: sonnet` under an Opus or Fable session, or `haiku` for
  mechanical work, and `general-purpose` as its type.
- `/model opusplan` is built in: Opus in plan mode, Sonnet after it, with no review.
  Mention it if the user only wants that split.

## Bot: desktop app

With neither `start_session` nor a terminal the user can reach, as in cloud and web
sessions, use Bot's Relay form.

You are here if you have `start_session` (`mcp__ccd_session__start_session`). Load it
with `ToolSearch`, along with `SendMessage`, `mcp__ccd_session_mgmt__get_session` and
`mcp__ccd_session_mgmt__list_sessions`.

**Start** each bot with `start_session`:

- `initiation: "user_asked"`, `context: "fresh"`, and the brief as `prompt`.
  `background` is required too: the overall goal, in a sentence or two.
- `name` and `title`: the bot's name.
- `model`: the current Sonnet, by full id. `effort: "medium"`. Neither can be higher
  than your own when you start it. If the user asked for more, tell them.
- `use_worktree: false`, so the bots share your folder and can read each other's files.
  Use `true` only for separate changes in a Git repo. Each bot then has its own copy
  and branch, can't see the others' work, and someone has to merge.
- Start them in the turn where the user asked. The app refuses a start in a turn that a
  bot's message or report began.
- **Lead from a session the user opened.** If another session started yours and the
  user is working from their phone, the app refuses to start any. Tell the user to run
  it in a session of their own. Don't look for another way in.

**Addresses** are session ids, `local_...`. Get yours from `get_session` with `self`. A
bot started earlier can't have the id of one started later, so put this in the brief:
"Look up addresses with `mcp__ccd_session_mgmt__list_sessions` and `{"linked": true}`.
Match on `name`." Start first whoever the others need something from.

**Messages** go through `SendMessage` with the id as `to`. A bot replies by copying the
`from` of the message it got.

**Checking what the user typed in a bot:** call
`mcp__ccd_session_mgmt__list_events` with the bot's id. What the user typed is a
`[user]` turn in their own words. Don't count the brief, a message marked as coming
from another session, or an app note, even where one shows as `[user]`.

**Reports** reach you by themselves when a bot ends a turn. When all have stopped and
you are idle, the app wakes you. Bots can also message you, but only need to when
stuck.

**Seeing them:** give the user a link to each: `[name](#local_...)`. For side by side,
offer `mcp__ccd_window__open_session_in`. On a phone they show up in the Claude app if
Remote Control is on for new sessions (Settings, Claude Code). Don't change that
setting yourself.

**Watch for:**

- A blocked action in a bot has to be approved by the user in that bot's session. Link
  it and give the words to paste.
- On a phone, a slash command may not be recognised in a brand new session. Sending
  "hi" first helps.
- Leave `permission_mode` out of `start_session`, so each bot inherits your mode.
  Passing `"default"` puts a bot in Manual mode, where the user approves its actions by
  hand. Never give a bot a higher mode than yours; that is the user's choice. A message
  between a session that skips permission prompts and one that doesn't is held, and
  dropped after about five minutes, because the app can't show the question.
- `archive_session` may not ask the user in auto mode. Get the yes yourself.
- The official agent teams don't work in the app.

## Bot: terminal

Not run. Best first:

1. **Background sessions.** Write each brief to a file first. Inside the quotes, the
   shell would act on any `$`, quote or backtick in it. Then run, once per bot:

   ```
   claude --bg --name api --model sonnet --effort medium "Read <full path to the brief> and do what it says."
   ```

   Each is a full session. The user sees them all with `claude agents` and opens one
   with `claude attach <name>`. Address them by name with `SendMessage`, and add
   `notify_when_idle: true` to hear when one stops. In a Git repo each bot moves to its
   own worktree before editing, so they can't see each other's changes and someone has
   to merge. Outside Git they share the folder. They start in the permission mode set
   in the user's settings, not yours.
2. **Agent teams**, if `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` was set before this
   session began. Start each bot with the `Agent` tool and a `name`. The user picks one
   in the panel under the prompt to read it and type to it. Teammates share the folder,
   and aren't restored in a new session. Experimental.
3. **Named sub-agents**, the `Agent` tool with a `name`. They can message each other
   and be woken, but the user can only look in on them from your session. Say so first.

**Checking what the user typed in a bot:** no way has been tried here. Ask the user.

## Bot: saved and standing agents

A saved agent is a file in `~/.claude/agents/` or a project's `.claude/agents/`.

- **Terminal:** add `--agent <name>` to `claude --bg`. The whole session runs as that
  agent.
- **Desktop app, by the user:** in a new session, type `@` and pick the agent before the
  first message. Only agents in `~/.claude/agents/` are offered. The session uses the
  model in the picker, not the one in the file.
- **Desktop app, by you:** not possible. `start_session` has no setting for it. The
  nearest thing is a brief that starts "Read `<path>` and take on that role". That
  passes on the instructions, but not the file's model or tool limits. Tell the user.

To keep a standing bot for a project, leave its session open and message it again. It
remembers its work, and any session in the app can find it with `list_sessions`.
