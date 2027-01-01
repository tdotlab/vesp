# Teamwork mode

Agree what "done" means, split the job into milestones, hand the work to sub-agents,
and let separate sub-agents try to prove it wrong. Unlike Swarm, it asks first, works
in layers, and keeps reports from the checkers.

One idea carries it: **whoever checks the work never sees the builder's reasoning.**
Checkers get the brief, the work and the commands. They do not get the worker's report,
your opinion, or a hint that it probably passes.

Every manager, worker and checker is a separate agent, started with your sub-agent tool.
Playing their part yourself is not this mode: if you can't start one, use Solo and say so.

Also read `teamwork-roles.md` (the text for each sub-agent), and
`teamwork-non-code.md` if the result is an answer, a report, a review or a proof.

There are three ways to run, and the user picks from those the host allows:

- **This session is the Sentinel** (suggest this where sub-agents can start their own).
  You agree the brief, start a fresh **manager** for each milestone and check what comes
  back. Read `teamwork-sentinel.md` before section 3.
- **Separate Sentinel.** A sub-agent does that, which leaves this session free. It
  needs three layers of sub-agents below this one.
- **No Sentinel.** You lead the whole run. The only choice where sub-agents can't start
  their own, and the cheapest.

The first two are **managed** runs, the last is **flat**. "The lead" below means the
manager in a managed run and you in a flat one. A job with one milestone needs no
manager: run it flat and say so. A manager does sections 3 to 5 for its milestone only.

## 0. Is this the right tool?

If one agent could finish the job in a sitting, say so and offer to just do it: even a
one-function job costs several agent sessions here. If the user says resume, or
`.teamwork/` holds a matching unfinished run, go to **Resuming**.

## 1. Agree on the brief

Look at the project first, so you only ask what it can't tell you. Ask in two rounds
and suggest an answer to every question. If a form can't hold them all, send another.

**Round 1.** Always ask, unless the user already said:

- **Size:** light (1 worker), standard (1-3) or heavy (up to 5, for migrations and
  risky systems). Suggest light for one contained change or a tight quota.
- **Checking:**
  - *One checker* (default): one fresh agent reads, attacks and audits each milestone.
  - *Full crew:* critic, challenger and auditor, separately. Costs far more tokens. Worth
    it when tokens are free or a miss would hurt. Heavy adds a second challenger.
  - *None:* nothing is checked, and the report will say so.
- **Sentinel:** this session, a separate one, or none. Offer what the host allows. This
  session runs on whatever model it was started with; a mid-sized one is enough.
- **Timer:** how often to check the team is still moving: every hour (default), every 3
  hours, or never. If the host file says this host can't wake itself, say so instead.
- How to staff the team, if the host file lists choices.

Then only what the request leaves open: what should exist at the end and for whom, what
must stay unchanged, how each requirement is checked (prefer a command that passes or
fails), and which shortcuts are off limits (mocking the hard part, skipping tests, new
dependencies, copying an implementation, reading tests to learn the answers). Don't
accept a check nobody could perform afterwards, such as "tests were written first".
Where the answer is fairly clear, put it in the brief for the user to correct.

**Round 2: models.** After round 1, ask model and effort for each level the run will
have: Sentinel (if separate), managers, workers (explorers too), checkers (the final
auditor too; none if unchecked). Offer only what the host file says it can set, by
exact name. If it can't set them, say what everything will run on.

**No answer is not an answer.** If a question comes back empty, ask again in plain text
and end your turn.

Write `.teamwork/<name>/brief.md`: the user's request word for word, the goal, numbered
requirements (R1, R2...) each with a check a new agent can perform on the result,
limits, off-limits shortcuts, size, checking, Sentinel, timer, staffing, models, and an
estimate of sub-agents allowing one fix round per milestone. For a command or API,
write out the exact call. Show it and **wait for a yes**. Until then the brief is all
you create. A detailed request isn't a yes, and nor is being asked for this mode. Then
mark it approved, with the date. Skip the wait only if the user said to go ahead
without questions; record that, and use the defaults.

## 2. Set up

- In a Git repo: leave uncommitted work alone and work on a new branch,
  `teamwork/<name>`. If uncommitted work is in the way, ask.
- Not in a repo, or Git writes are blocked: work in the folder, keep a copy of the
  starting files in `scratch/`, and say nothing was committed.
- Run the existing tests once and record the result, so old failures aren't blamed on
  the team.

## The gate script

It keeps the paperwork: who was asked to check what, and whether a verdict still counts.
Run `scripts/team.py` in this skill's folder:

```
python <skill folder>/scripts/team.py new <name> --checks one|full|none --every <minutes, 0 for none> --estimate <agents>
```

It prints the command to use from then on, written `TEAM` below. If `python` isn't
found, try `python3` or `py`. Tell the user the `TEAM show --follow` command: it lets
them watch without costing a token.

The run folder:

```
.teamwork/<name>/
  brief.md      agreed goal; only the user changes it
  plan.md       milestones, file ownership, order
  progress.md   current state and next action; rewritten, kept short
  log.md        one line per event, written by TEAM
  work/         worker and explorer reports
  gates/        one verdict file per check; TEAM names them
  scratch/      throwaway scripts, one folder per sub-agent
```

Sub-agents write long results to these files and reply with a path and a sentence.
Product code and real tests go in the project, never in `.teamwork/`.

## 3. Plan

For unfamiliar code, send 1-3 explorers (read-only) with different questions. Write
`plan.md` with a heading for each milestone (`## M1 ...`), each leaving something
working, the requirements it covers (by number) and the files each worker owns. Two
workers never own a file at the same time. Every requirement belongs to a milestone.

## 4. Run each milestone

Log each sub-agent as you start it: `TEAM log "started worker: parser"`. `gate` logs
the checkers itself.

1. **Build.** Start the workers. Independent ones go in parallel.
2. **Look.** Confirm the files changed and the checks run. Judging quality is the
   checker's job.
3. **Gate.** `TEAM gate M1 reviewer`, or `TEAM gate M1 critic challenger auditor` for a
   full crew. It prints a verdict path for each. Start a fresh checker per path, in
   parallel where the host allows, then `TEAM check M1`.
4. **Fix.** Give findings to a worker, then gate again with **one new checker**
   (`reviewer`), in either kind of run.
5. **Record.** When `check` says PASSED and the verdicts you read agree, commit on the
   branch if there is one, and update `progress.md`. That `check` is what records the
   pass, so run it before anyone starts the next milestone.

What doesn't need a new round:

- **Nothing changed.** Passes still count. If one verdict is missing or unreadable,
  rerun only that checker.
- **"Not checked".** Start one follow-up checker on exactly those items:
  `TEAM gate M1 followup --covers gates/<file>.md`. If nobody can check them, ask the
  user, and `TEAM accept` what they agree to.
- **A finding that is wrong.** Disprove it with a command and its output:
  `TEAM accept gates/<file>.md "how you know"`.

Never write or edit a verdict file yourself, and don't build what you are about to
judge. The script can't tell who wrote one, so a faked check looks like a real one.

`check` reads form, not sense. Read each verdict: a PASS that describes wrong behaviour
anywhere is a FAIL, so have it fixed. A missing verdict or a crash is a FAIL.

If a checker's command was refused because nobody could approve it, that is no flaw in
the work. Tell the user the exact command; don't send more checkers into the same wall
or disguise the command.

With **no checkers**, skip the gate and section 6, run each requirement's check
yourself, and report it all as unchecked.

Fix a gap without making the tool worse at its job. Start each sub-agent with the model
and effort the brief gives its level, and say if the host refuses one. Don't write
product code yourself. If a sub-agent dies, check what it left on disk first.

## 5. Survive being walked away from

After each step, `progress.md` must let someone with no memory carry on. If your context
is filling up, update it: a manager then replies `HANDOFF`, and in a flat run or as the
Sentinel you tell the user to start a new session with "teamwork resume <name>".

Don't send progress messages upward; each one costs the reader a turn. Log instead:
`TEAM log "M1 gate failed: empty input crashes"`.

If the timer is on, set it up as the host file says before your first sub-agent. When
it reports quiet, follow **When the timer goes off** in `teamwork-sentinel.md`.

Before the user leaves, say what could stall it: a permission prompt nobody answers,
the computer sleeping, or the session closing.

## 6. Final audit

With two or more milestones: `TEAM gate final auditor`, start one fresh auditor that
took no part, then `TEAM check`. A FAIL is a fix milestone followed by a new auditor.
With one milestone, its gate is the final audit, so give that checker the final
auditor's text too.

Then run `TEAM finish`, stop the timer and anything it scheduled, and report: what was
built, each requirement with its check and result, what wasn't tested or was set aside
and why, sub-agents used, and where the work is. Leave merging to the user.

## Stop and ask when

- the same milestone fails its gate three times, across all its managers
- a requirement is wrong, impossible or contradicts another
- the work needs something the brief didn't cover: a new cost or account, a deploy, a
  push, a deletion, a message to someone
- the run is heading well past the estimate

These hold even when the user said to go ahead without questions: that skips the wait
on the brief, nothing else. If the third failure is only about input the project doesn't
have, say that, and offer to stop with the finding listed as open.

A manager can't ask: it replies `BLOCKED`. Say what is stuck, what was tried and what
you recommend. Never lower a check to get a pass.

## Resuming

Read `brief.md`, `plan.md`, `progress.md`, the end of `log.md` and the Git status, and
run `TEAM check`. Trust files over memory. If several unfinished runs exist, ask which.
Then carry on in the shape the brief agreed: in a managed run, start the timer and a
manager, and don't build or check anything yourself. A failed or stale gate is rerun
before anything is built on it.

## Relay: sub-agents, but no shared files or no Python

There is no script, so you do its job. Keep the verdicts and the log yourself, give
each checker the request and the work itself, and if anything changes after a check,
have it checked again. A timer still works if the host can wake you: look at whether
the manager is still running.

## Solo: no sub-agents

Write the brief and get the yes as above, then do the milestones yourself. Check each
as a separate step against the user's words, and report it as a self-check, never as
audited. Offer the better check: the user opens a fresh chat and gives it the brief, the
work and the reviewer's text. There is no Sentinel and no timer.
