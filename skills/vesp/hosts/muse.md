# Muse

- Start members with `subagent.spawn`, the prompt in `message`. It returns at once.
- Then run `BOARD wait --as lead` yourself, again and again, until the job is done.
- Members can see your whole conversation. Keep your opinion of the work out of it
  until the verifier has given its own.
- If a safety check stops you acting on something the board printed, ask the user.
- **Models:** can't be set.
- They share a small VM. Use two or three workers.
- Keep the project in the persistent workspace, not a temp folder.
