# Vesp

One skill that splits a job between agents and takes whatever form your host allows.
It replaces the separate [Swarm](https://github.com/tdotlab/swarm),
[Teamwork](https://github.com/tdotlab/teamwork), [Bot](https://github.com/tdotlab/bot)
and Orchestrator, one at a time. **So far only Swarm has moved in.**

The job picks the mode. The host picks the form:

| Your agent has | What Vesp does |
| --- | --- |
| Sub-agents that share your files and can run Python | **Full.** Members talk on one shared message board, with a verifier checking the work |
| Sub-agents, but no shared files or no Python | **Relay.** The lead passes the messages itself |
| No sub-agents | **Solo.** One agent does the pieces in order, then checks its own work and says so |

A weak host never gets a refusal. It gets the reduced form, told to you in one line.

## Install

Claude Code, Codex, OpenCode and [others](https://github.com/vercel-labs/skills):

```sh
npx skills add tdotlab/vesp -g
```

A chat app that takes one upload: zip the `skills/vesp` folder and give it that.

A chat app that refuses a skill with a script in it (Gemini Chat): run
`python tools/noscript.py` and upload `dist/vesp-noscript.zip`. It is built from the
same files, without `board.py`, so it has only the Relay and Solo forms.

Hermes: clone this repo and add the full path of its `skills` folder to
`skills.external_dirs` in `~/.hermes/config.yaml`. Hermes may rewrite installed
skills by itself, so point it at a copy you don't mind losing.

If the standalone `swarm` skill is also installed, both answer to "swarm". Keep one.

## Use

    /vesp Add input validation to the users, orders and products handlers, with tests

It starts right away, without questions or a plan to approve. In the Full form, watch
the board live with `python .swarm/<name>/board.py show --follow`. The run stays in
`.swarm/<name>/` inside your project, so a new session can pick it up.

It uses many more tokens than one agent. Members sleep in a waiting command, which
uses none while it sleeps.

## Layout

    skills/vesp/SKILL.md      router: which mode, which form, rules for every form
    skills/vesp/modes/        one file per mode
    skills/vesp/hosts/        one file per host: shared notes, then a section per mode
    skills/vesp/scripts/      board.py, the message board (standard library, Python 3.9+)
    tools/noscript.py         zips the skill without the board, for hosts that refuse scripts

## What the board can't see

File ownership is checked, not enforced. Nothing stops a member writing to a file
it doesn't own.

The board notices such a change only if the file's owner was not writing at the
time: before it started, while it slept in `wait`, or after it stopped. The warning
says which, and `done` lists it again. It goes to the lead, and to the owner if it
is still there.

It misses a change made while the owner is busy, which includes the short moments
between two waits. The owner's own edits and someone else's look the same. A change
that is put back before the board looks is missed too, and so is anything changed
during a `wait` that the agent's command limit cut off.

A warning is not proof that another member did it. It could be you, the lead, a
formatter, or a command the owner left running. It also assumes `wait` really holds
the member: an agent that moves it to the background and keeps editing would set off
a false one.

For a worker that owns no files, such as a researcher, what gets checked is what it
posted. Its pass stops counting when it posts again, except for a last word given with
`leave` after the pass, which `done` lists as unchecked. The board doesn't see the sources,
so a page or file that changes afterwards goes unnoticed, and it can't tell whether the
verifier opened any of them.

The Relay and Solo forms have no board, so none of these checks happen there.

## Test

    python -m unittest discover tests

No models and no network. They cover the board, not how well any model follows the
skill. What has been run with real agents is in [docs/STATUS.md](docs/STATUS.md).
