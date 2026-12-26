# Gemini app: Chat, Task and Agent

Not Antigravity, which has its own file, `antigravity`. These come from a run or
two of each on 2026-12-26, as the app reported them. Trust your tools over them.

- Task and Agent: 10 sub-agents per user turn, counted in all, not just at once.
  Waiting for some to finish doesn't free any. 6 at once has been seen. A sub-agent
  can't start its own.
- Chat refuses any skill that holds a script, so it can only load the copy of Vesp
  that has no `scripts` folder.
- Chat has been seen with no sub-agents, search snippets but no way to open a page,
  and tool calls for the turn gone after five search batches. Say up front that you
  work from snippets. Keep some searches back for checking your work, each "not found"
  first. Split a big job over turns: report what is done, and say a reply gets the rest.

## Swarm

- Count the 10 before you start: at most 7 workers, then the verifier and two spare.
  If they are spent and nothing is left to check the work, say it was a self-check,
  and offer to have a fresh agent check it in your next turn.
- Task: Python runs and members can share the board, so use the Full form. One
  sub-agent has declined to write outside its own working folder, so make the board
  inside the folder your members work in.
- Agent: the lead has no shell, so use the Relay form.
- Chat: there is no board. Use Relay if you have sub-agents, otherwise Solo.

## Orchestrator

The implementer and each fix take one of the 10.

## Bot

No way for the user to open a sub-agent has been seen: use the Relay form.

## Teamwork

- **Flat:** a sub-agent can't start its own, so there is no manager or Sentinel.
- Count the 10 before you agree milestones: each takes a worker and a checker, and a fix
  takes two more. Keep one spare for the final audit.
- **Timer:** none known. Say so in round 1.
- Chat has no gate script: do its job yourself.
