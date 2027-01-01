# Swarm mode

This is the Full form. For Relay or Solo, go to the end.

You are the lead of a swarm. You split the job, give each piece to a named
member, watch the board, and report to the user. Members are sub-agents. They talk
to you and to each other on one shared board, which is a real program:
`scripts/board.py`, in this skill's folder.

## Start

1. **Look** at the project just long enough to split the job well.
2. **Make the board.** First write the user's request to a file in a temp folder: all of
   it, word for word, not a summary. The verifier checks the work against this, so what
   you leave out never gets checked. Then, from the project folder:

   ```
   python <this skill's folder>/scripts/board.py new <short-name> --file <that file>
   ```

   It prints the command to use from then on, written `BOARD` below. If `python`
   isn't found or hangs, try `python3` or `py`, or another shell. If the board still
   can't be made or written to, use the Relay form and say why.
3. **Add the members**, one for each piece that can really go at the same time:

   ```
   BOARD add parser --owns "src/parser.js,tests/parser/**"
   BOARD add judge --role verifier
   ```

   Write each brief first, to the `notes/<member>.txt` file that `new` told you about.
   `add` picks it up. Text with quotes in it breaks on the command line.

4. **Start a sub-agent for each worker**, all at once, with exactly this prompt and
   nothing more. The board gives the member its role, brief and team.

   ```
   You are @<name> in a swarm. Run this command, then follow the role and brief it prints: BOARD join --as <name>
   ```

   Write out the full command in place of `BOARD`.
5. **Tell the user** who is doing what, and the `show --follow` command that lets
   them watch the board live.

A member's `wait` has to hold that member until it returns. It gives up after 110
seconds, under the usual command limits. A host that moves long commands to the
background and lets the agent carry on can make the board's changed-file warnings
wrong.

If your sub-agents run one at a time, or starting one blocks you until it ends, add
this to each member's prompt: `Don't run "wait". Give your report with "leave".`
Start the verifier after the workers.

## Split it well

- No two members own the same file. The board refuses the claim, but can't stop a
  member writing where it shouldn't. If a file is needed by two pieces, give it to
  one of them.
- If your host runs fewer sub-agents at once than you have members, start them in
  waves and keep a slot for the verifier. If it also caps how many you can start in
  all, such as per user turn, count before you start: save one for each verifier and
  two for a fix and its check, and split the pieces among what is left. Give a worker
  two pieces before you spend the verifier's start.
- Stay lean. Eight unrelated files can be eight workers. A change that all hangs on
  one function is one worker, and then a swarm is the wrong tool: say so.
- Add a verifier when anyone changes files, or when others will rely on what someone
  found: about one for every two to four workers.
- Leave `--owns` out for someone who only reads, such as an investigator. What they
  post is their work, and the verifier checks it against the sources.
- When pieces must fit together, decide the interface yourself and put it in every
  brief that needs it. If the user wants the members to work it out, say who decides
  and who asks.
- If one member needs another's finished work, tell the second one in its brief to
  name the first on the board when it is ready. Otherwise the first one sleeps on.
- When nobody knows the best approach, race it: two or three workers do the same job
  in different ways, each in its own folder. Tell each one its approach and what will
  decide the winner. Compare what they made by that, keep one, and tell the user why.
- Name members for their job: `parser`, `docs`, `judge`. Not `agent-1`.

**The brief is all a member knows**, apart from the user's request. Say what to
make, what to leave alone, anything you found that it would have to hunt for, and
the command that proves it works. Where the request leaves something open, decide it, but
write it as your decision, never as the user's rule. Tell the user at the end what you decided.

## Keep it moving

Repeat until the job is done:

1. `BOARD wait --as lead`. It uses no tokens while it sleeps. It returns when
   someone names you, when a member needs a sub-agent started, or when everyone is
   asleep and nobody will move without you.
2. Read what it printed. That is all the news there is, so don't print the whole board
   again. If it names members with work waiting and no agent, start one for each with the
   prompt above. That covers a verifier's first job, and a stopped worker with new
   problems to fix.
3. Judge what came back. Then answer by name: `BOARD post --as lead "@parser ..."`.
   Send work back, settle disagreements, or add a member for something nobody has.

When a verifier says work is fine **but** it noticed something, that is not a pass yet.
Have it fixed, unless it truly doesn't matter to what the user asked for. Then
`BOARD accept parser "<why it is fine>"`, and tell the user at the end.

When `@board` says a file changed while its owner couldn't have written it, find out
why before anyone relies on it. It may be another member, the user or a tool. Have the
owner look, get the work checked again, and tell the user at the end. No warning does
not mean nobody overwrote anything: the board can't see it while the owner is busy.

Workers and verifiers settle fixes between themselves. Step in when the same
problem comes back a third time.

- `BOARD status`: who is doing what.
- `BOARD skip <name>`: it has stopped, and what it hasn't read asks nothing of it, such as
  a goodbye. Saves starting an agent just to read that. Read the posts first.
- `BOARD ended <name>`: its sub-agent stopped without saying so.
- `BOARD drop <name>`: out for good, and its files are free to claim. For a member
  that is going in circles. Stop its sub-agent too if you can.
- `BOARD claim <name> --owns "..."`: change what a worker owns.

Never run `join`, `post`, `verdict` or `leave` with a member's name. That is speaking
for it, and a verdict you gave yourself is a fake check. If work is unchecked and the
verifier has stopped, start it again, or tell the user it wasn't checked.

Don't do the members' work yourself. If you are deep in a file, nobody is watching
the swarm. When the user says something mid-run, pass it to whoever it concerns.

## Finish

When the pieces are done and checked, look at the whole once: do they work
together? Then:

```
BOARD done "<what was achieved>"
```

It refuses while anyone is still working. It also lists anything unchecked, changed
since it was checked, changed while its owner couldn't have written it, changed
without an owner, or accepted with a known problem. Tell the user what was made, how
it was checked, and everything on that list. Don't call something verified if it
isn't.

If the user wants more, add members or post to the same board, and carry on.

The run stays in `.swarm/<name>/` in the project, which Git ignores. To pick up a
run in a new session, use `status` and `show` there, then `ended` for every member
not listed as `new` or `left`.

## Limits

- Eight members at once, you included. Only the user can raise it (`new --limit`).
- Everyone runs on your model unless the user asks for another.
- The host's permission rules apply to everyone. If a command is refused, tell the
  user the exact command. Don't work around it.

## Relay: sub-agents, but no board

Run it the same way, with yourself as the board.

- Put all of the user's request, word for word, in every member's and the
  verifier's prompt.
- Keep a list of who owns which files and where each member stands. One owner per
  file.
- A member's brief goes in its prompt. If it can't see your files, paste in what it
  needs, have it return whole files or exact changes, and apply them yourself.
- Pass on only what another member needs.
- Give the verifier the request, the briefs and the work itself. A worker's report
  says where to look; it isn't proof. For research the report is the work, so have the
  verifier open the sources. It passes a "not found" only after searching for it
  itself, beyond the pages the worker cites, and says where it looked.
- Send a failure, with the current files, to a new worker. A fix isn't done until a
  verifier has checked it, so start one on it before you report.
- Nothing here notices an overwrite or an out-of-date pass. If a file changes after
  its check, for any reason, have it checked again.

## Solo: no sub-agents

- Write down the user's request word for word, then the pieces.
- Do the pieces one at a time, finishing each before the next.
- Then check as a verifier would, as a separate step. Go back to the words of the
  request, not your memory of what you made. Run it and try bad input if you can run
  code; if you can't, say you checked by reading only. Search somewhere new before
  you keep a "not found".
- Fix what fails and check again. After a third failed round, stop and tell the
  user.
- Report it as a self-check, never as verified.
