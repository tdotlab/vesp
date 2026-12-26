# Claude Code

- Start members with the `Agent` tool, `general-purpose`, in the background, all in
  one message. Don't use `Explore`: it may not be able to run the board.
- Run `BOARD wait --as lead --seconds 1800` as a background command. You are woken
  when it returns, so end your turn and the user can keep talking to you. Then read
  that command's output file: the posts are in it.
- **Models:** the `Agent` tool's `model` and `effort`, if the user asks.
- On Windows, `python` can hang in the Bash tool. Use the PowerShell tool for `new`.
  After that, use the exact command it prints.
