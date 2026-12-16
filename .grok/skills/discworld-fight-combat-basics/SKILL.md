---
name: discworld-fight-combat-basics
description: >
  Discworld MUD fighting guide: combat basics.
  Does not stamp ready for human UAT.
---

# Combat basics

Companion to `mud-skill` and `discworld-mud`. Surfaces: **fight** (#23, #26 FIX).
No invented host, port, or credentials.

**Sources (link-out):**

- https://discworld.starturtle.net/lpc/playing/documentation.c?path=%2Fhelpdir%2Fkill
- https://discworld.starturtle.net/lpc/playing/documentation.c?path=%2Fconcepts%2Ftaskmaster

## LOCKED

1. LOCKED — Use `kill` only with human OK; parse target names from room text.
2. LOCKED — Loot only when rules and human allow; quest items need explicit OK.
3. LOCKED — Illegal acts (guards) — stop when game warns.
4. LOCKED — Chain with `consider` and `wimpy` sibling leaflets.
5. LOCKED — Do not move while a fight is open. `kill` can time out on `You prepare to attack` after the fight has already started. `Queued command: <direction>` means a move was sent during combat. Stay in the room until `You kill`, or until the target is gone and the prompt is a normal room with no `Hp:` rounds. Then loot and bury. A timeout is not permission to walk.
6. LOCKED — Guild strikes need a fight first. `slash` and `bash` before `kill` answer `you are not fighting`. Send them only after a fresh `Gp:` line is high enough for one strike (a slash costs about 32 GP). A missing `Gp:` line is not a full pool. Stop when the game says `can't muster the energy`. Use the target's last word (`kill dog`, not the whole room line). `smash` with a knobbly mace is refused; use `bash`.

## UNKNOWN

- Damage formulae — not required for playbooks (helpdir kill focuses on syntax).

## Do not

- Invent room ENAMEs or login details.
- Stamp ready for human UAT (Bob only).
