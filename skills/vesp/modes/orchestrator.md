# Orchestrator mode

One model plans and reviews, another does the work. You are the planner and reviewer;
a sub-agent is the implementer, on a cheaper or faster model where your host lets you
choose. Judgment goes where it matters, and the noisy tool output stays out of your
context.

This is for one job done in order. Pieces that can go side by side are Swarm.

## Start

1. **Look**, without changing anything. If it is a question, or the change is tiny, just
   do it and say you didn't need the mode.
2. **Pick the models.** You plan on this session's model. For the implementer, use what
   the user named. Otherwise your host file decides: if it says what to build on, or to
   pass nothing, do that and don't look for another. Only if it doesn't say, take the
   next one down that your host offers. If there is none below yours, or it can't be set,
   use yours and say both run on the same model: you still get a clean context and a
   review. You can't change your own model, so a different planner is the user's switch
   to make.
3. **Say** in one line who plans, who builds and on what. Don't wait for approval; ask
   only if you can't tell what the job is.

## Plan

The implementer knows nothing but its prompt. Fill in the `<>` parts:

```
You are the implementer. Another agent planned this and will check your work.

The user's request, word for word:
<request>

Goal: <what must be true at the end>
Context: <what you found: files, conventions, constraints>
Steps: <in order>
Check: <each command and what it should print>
Stop and report if: <concrete things, such as a file that isn't what you expected, or a
change needed outside these files>

Do these steps and nothing else, and run every check. If a stop condition holds, or
something doesn't fit the plan, stop and say so. Don't guess. Don't commit, push,
publish or delete anything unless this prompt says to. Don't start other agents.
End with: DONE, NEEDS A DECISION or FAILED; what you changed; each check and passed or
failed; anything you are unsure of. For a check that passed, give no output and no
counts. Give output only for one that failed or is too slow to run twice.
```

Where the request leaves something open, decide it, mark it as your decision, and tell
the user at the end. Then start the implementer and leave the files alone while it works.

## Review

Read the changes themselves, not only the report. Then, before you decide anything, run
each check with a command of your own, even one the implementer says passed. Leave one to
its report only if it takes many minutes, costs money, reaches outside the project or
can't be run here. It isn't done if nothing changed, a check is missing, failed or was
weakened, the reply was cut off, or something outside the plan was touched.

Then do one of these:

- **Accept it.**
- **Send it back** with the findings. Use the same implementer if your host lets you
  message it and the fix is small. Start a fresh one if the plan changed, it is going in
  circles or its context is full: give it the plan, what is already done and the
  findings.
- **Ask the user**, when the choice is theirs.

Don't fix it yourself. After a third failed review, stop and tell the user what is
stuck.

## Finish

Say what was built, what nobody checked, and which models did what. Give every check a
line:

```
<command> | I ran it after the build: <last line it printed for you>
<command> | I did not run it (<why>); the implementer says <result>
```

The first kind needs a command in your own session. Without one, use the second.

Your review is a second look at the build, not at your own plan, so don't call it
independent.

## Relay: the implementer can't see your files

Paste what it needs into the prompt, have it return whole files or exact changes, apply
them yourself and run the checks.

## Solo: no sub-agents

Write the plan out first. Build from it. Then, as a separate step, go back to the user's
words, not your memory of what you made, and check the result as above. Report it as a
self-check. After a third failed round, stop and tell the user.
