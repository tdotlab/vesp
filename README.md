# Vesp

One skill that splits a job between agents and takes whatever form your host allows.
It puts [Swarm](https://github.com/tdotlab/swarm),
[Teamwork](https://github.com/tdotlab/teamwork), [Bot](https://github.com/tdotlab/bot) and
[Orchestrator](https://github.com/tdotlab/orchestrator) in one place.

The job picks the mode:

| Mode | For |
| --- | --- |
| Orchestrator | One multi-step job: one model plans and reviews, another builds |
| Swarm | Several pieces at once, on one shared board with a verifier |
| Bot | A few agents you can open, read and steer one by one |
| Teamwork | A long job you agree first and walk away from, with independent checkers |

The host picks the form:

| Your agent has | What Vesp does |
| --- | --- |
| Sub-agents that share your files and can run Python | **Full.** Swarm members talk on one shared board with a verifier; Teamwork checkers report to a script that tracks what was checked. Orchestrator needs no Python. Bot's Full form needs agents you can open and type to |
| Sub-agents, but no shared files or no Python | **Relay.** The lead passes the messages itself |
| No sub-agents | **Solo.** One agent does the pieces in order, then checks its own work and says so |

A weak host never gets a refusal. It gets the reduced form, told to you in one line.

## Install

Claude Code, as a plugin:

```sh
claude plugin marketplace add tdotlab/vesp
claude plugin install vesp@tdotlab
```

Codex, OpenCode and [others](https://github.com/vercel-labs/skills), or Claude Code without
the plugin:

```sh
npx skills add tdotlab/vesp -g
```

A chat app that takes one upload: zip the `skills/vesp` folder and give it that.

A chat app that refuses a skill with a script in it (Gemini Chat): run
`python tools/noscript.py` and upload `dist/vesp-noscript.zip`. It is built from the
same files, without `board.py`, so it has only the Relay and Solo forms.

Gemini Chat couldn't use that zip either (one try). Unzip it, make a plain skill by
hand in the app from `SKILL.md`, and give it `modes/swarm.md` and `hosts/gemini.md`.
That loaded and ran Swarm. Teamwork's files haven't been tried there.

Hermes: clone this repo and add the full path of its `skills` folder to
`skills.external_dirs` in `~/.hermes/config.yaml`. Hermes may rewrite installed
skills by itself, so point it at a copy you don't mind losing.

If the standalone `swarm`, `teamwork` or `bot` skills are also installed, both answer to
the same word. Keep one.

## Use

    /vesp Add input validation to the users, orders and products handlers, with tests

Swarm starts right away, without questions or a plan to approve. In the Full form, watch
the board live with `python .swarm/<name>/board.py show --follow`. The run stays in
`.swarm/<name>/` inside your project, so a new session can pick it up.

It uses many more tokens than one agent. Members sleep in a waiting command, which
uses none while it sleeps.

## Orchestrator

    /vesp orchestrator: move the settings page to the new form components

Your session plans and reviews, and a sub-agent builds, on a cheaper model where the host
lets you choose. The plan carries your words, the checks to run and when to stop and ask.
The planner reads the changes itself, sends them back if they fall short, and stops after
three failed reviews. Where no sub-agent is possible, one agent does the three steps in
order.

Hermes users can also have it as an entry in the model picker, with no skill: see the
[prototype plugin](extras/hermes-orchestrator/README.md).

## Bot

    /vesp bot: one on the API, one on the docs. The docs bot needs the final routes.

Up to three real sessions you can open and type to. Your session leads: it gives each its
own files, passes news between them and checks their work. Where the host only has hidden
sub-agents, you talk to them through the lead, and it says so.

## Teamwork

    /vesp teamwork: add CSV export to the orders page

For a long job you want to agree once and walk away from. It asks first: how big a team,
how much checking, who watches the manager and how often. Then it writes a brief with a
check for every requirement and waits for your yes.

Work goes in milestones. The checkers never see the builders' reasoning. By default one
fresh checker per milestone tries to break it, challenges its assumptions and audits the
evidence; a full crew of three is a choice, and so is no checking, which is reported as
unchecked. Where sub-agents can start their own, your session acts as a Sentinel that
starts a manager for each milestone and reads the verdicts itself.

The Sentinel's timer (hourly by default, or every 3 hours, or off) only asks whether the
team is still moving. Where a background command can wake the agent, `team.py watch`
sleeps without using tokens. The host notes say which hosts can.

Watch a run with `python .teamwork/<name>/team.py show --follow`.

## Layout

    skills/vesp/SKILL.md      router: which mode, which form, rules for every form
    skills/vesp/modes/        one file per mode
    skills/vesp/hosts/        one file per host: shared notes, then a section per mode
    skills/vesp/scripts/      board.py, Swarm's board, and team.py, Teamwork's gate script
                              (standard library, Python 3.9+)
    tools/noscript.py         zips the skill without the board, for hosts that refuse scripts
    extras/                   the Hermes model-picker plugin for Orchestrator
    .claude-plugin/, plugin.json   plugin manifests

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

## What the gate script can't see

`team.py` reads files. It can't tell who wrote a verdict, whether an agent was started at
all, or whether what a verdict says is true. In testing, a very small free model started
no agents, wrote its own "PASS" files and was told the milestone passed. A mid-size one
ran the process properly. If it matters, look in your agent's own list of sub-agents.

A verdict stops counting when the project's files change after the check started. Once
`check` has recorded a milestone's pass, later milestones don't undo it; the final audit
is what covers the end result. The timer sees that files changed, not who changed them,
so your own edits, or a loop that keeps writing, look like progress.

## Test

    python -m unittest discover tests

No models and no network. They cover the two scripts, the script-free build and the Hermes
plugin's routing, not how well any model follows the skill. What has been run with real agents is in [docs/STATUS.md](docs/STATUS.md).
