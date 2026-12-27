# Freebuff

From one Swarm run on 2026-12-26. Trust your tools over this.

- Sub-agents share your files and can run Python, so the Full form works.
- One level: a sub-agent can't start its own. 4 at once has been seen; the tool's text
  says 6 per call and 20 running.
- Starting sub-agents blocks you until they finish.

## Swarm

Add to each member's prompt: `Don't run "wait". Give your report with "leave".` Start the
verifier after the workers. Not confirmed: it may be handed the conversation so
far, so don't count on it starting blank.

## Teamwork

**Flat**, with no Sentinel and no timer. Not tried.

## Bot

The user can't open a sub-agent, so use the Relay form. Not tried.
