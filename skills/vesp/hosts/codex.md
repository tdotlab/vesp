# Codex

- Start members with `spawn_agent`, the prompt as its message. If it has
  `fork_turns`, pass `"none"`; if it has `fork_context`, leave it off. Members only
  need the prompt.
- Then run `BOARD wait --as lead` yourself, again and again, until the job is done.
- The sandbox must let you write in the project folder. If `new` is refused, tell the
  user that allowing it gets them the board, and carry on in the Relay form
  meanwhile.
- Three sub-agents at once may be the limit. If a start is refused for that, use
  fewer.
- On Windows, folders that Python's `tempfile` makes inside the sandbox can't be
  opened or deleted afterwards. If a worker needs temporary files, put this in its
  brief: "Make temporary folders with `os.mkdir` inside the project, not `tempfile`,
  and delete them."
