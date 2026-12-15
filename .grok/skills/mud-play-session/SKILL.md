---
name: mud-play-session
description: >
  Discworld play client: python tools/play_session.py, cmds.txt queue,
  play-console.txt, pager blanks, and one listed exit at a time. Use when
  the user says play session, cmds.txt, play-console, log in and play, or
  /mud-play-session. Does not stamp ready for human UAT.
---

# Play session

Companion to `mud-skill` and `mud-spectator`. The client is
`tools/play_session.py`. No passwords in git.

## LOCKED

1. Run `python tools/play_session.py` from the directory that contains
   `account.txt`. Fields are `host`, `port`, `name`, and `password`.
   The client sends the name, then the password, and writes `********`
   in `play-console.txt` wherever that password appeared.
2. Startup truncates `cmds.txt` and `play-console.txt`. Do not start a
   second client. Do not truncate `cmds.txt` while this one is running.
3. Append commands with UTF-8 and no BOM. `[[BLANK]]` sends a real blank
   line. `[[QUITSESSION]]` closes the socket without a game command.
   `quit` is a game command. Wait for `Do come again!` before treating
   the session as closed (`mud-skill`). The process can still be running
   after that line. Append `[[QUITSESSION]]` then, and only then. A clean
   close is exit 0. Do not start a second client to replace it.
4. Movement and `quit` wait 4 seconds. Other commands wait 2 seconds.
   Quiet time is 0.4 seconds. Incoming text refreshes a 600 second idle
   timer. If the queue is empty and the screen is quiet, send the next
   command. Do not pace play on a one-minute loop.
5. SGR sequences (ESC codes that end in `m`) stay in the log so
   `mud-spectator` can paint them. Other escapes are dropped. Strip all
   escapes before matching game text.
6. If the game says throw the other copy out, send `y`.
7. Send nothing until an `obvious exits` line. A queued `look` at login
   is not that line. Finish a pager (`return to continue`, `press return`,
   `h for help`) with one blank before the next command. The client sends
   that blank itself when the page arrives in the same read.
8. Move on one direction from the latest `obvious exits` line in text
   that arrived after the command was sent. Flatten newlines first, then
   replace ` and ` with a comma, and take the list up to the period.
   Read at least the last 8000 characters; talker spam hides a short tail.
   Do not test a direction with a substring check: `west` is inside
   `southwest`. A compass word that is only in the room prose is not an
   exit. A bad move prints `What?`, `That doesn't work.`, or
   `Try something else.`
9. Lines that start with `>> ` in the log are commands already sent.
   Do not walk by replaying old `>> ` markers.

## Do not

- Put `account.txt`, a password, or a token in the repo.
- Stamp ready for human UAT (Bob only).
