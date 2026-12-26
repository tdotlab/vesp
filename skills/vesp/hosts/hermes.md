# Hermes

- Start members with `delegate_task`, `tasks=[{goal, context}, ...]`. Put the prompt
  in `goal`, unchanged.
- **In a chat** it returns at once. Run `BOARD wait --as lead --seconds 1800` as a
  background terminal command with `notify_on_complete`, then end your turn.
- **In a one-shot or cron run** it blocks until the members finish, so you can't act
  in between. Put the verifier in the same batch as the workers. A one-shot run may
  start only two sub-agents in total (`delegation.oneshot_max_children`), so tell the
  user a swarm belongs in a chat.
- At most 10 at once by default (`delegation.max_concurrent_children`). One level of
  sub-agents is enough.
- **Models:** `run_provider`, `run_model` and `run_effort` on each task, if you have
  them (the `any-model` plugin) and the user asks. Otherwise there is no choice.
- Members can't ask the user to approve a command, so a risky one is refused, or
  approved without asking if `delegation.subagent_auto_approve` is on.
- Hermes may rewrite installed skills by itself after a run. Install this one as a
  copy, not a link to a Git folder.
