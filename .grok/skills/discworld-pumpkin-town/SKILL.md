---
name: discworld-pumpkin-town
description: >
  Discworld Pumpkin Town newbie area after menu N: guild lessons, god
  offerings, beetle alignment, pumpkin training, and the one-way travel
  door. Use when the user says Pumpkin Town, newbie quests, travel agency,
  choose nationality, or /discworld-pumpkin-town. Does not stamp ready for
  human UAT.
---

# Pumpkin Town (saved character)

Companion to `mud-skill` and `discworld-character-creation`. Facts below were
shown in game text on plain TCP port 4242 (playtest 2026-12-13). Do not invent
room paths that were not walked.

## LOCKED

1. Menu `N` (new saved character) starts in Pumpkin Town. Guest menu `G` still
   starts in the Mended Drum. Do not treat those as the same first room.
2. If login says throw the other copy out, send `y`. Wait for an `obvious exits`
   line before the next command.
3. The travel agency (west of the southwest square) has a glowing door. `enter
   door` and `choose <nation> <region>` leave Pumpkin Town forever. Do not use
   either unless the human says to leave. `info` is safe. `info <nation>` is the
   next step the hint names.
4. `info` listed: Howondaland, Djelibeybi, Morpork, Lancre, Ephebe, Klatch,
   Agatea, Omnia, Brindisi, Istanzia, Uberwald, D'reg, Tsort, Genua. The sign
   names Ankh-Morpork (Morpork) and Bes Pelargic (Agatea) when the player does
   not know what to pick. The agent says do the useful town tasks first.
5. Those tasks, in the agent's words: a weapon and a satchel from the Equipment
   Emporium, pumpkin training in the Combat Crib, the guilds in Guilds Grove,
   and alignment if a god will be worshipped.
6. Combat Crib is the horse-manure shed south of the southwest square. Exits
   are north and down. The pumpkin hangs in the shed. `down` is the morgue
   (corpse on the table), not the pumpkin. `consider pumpkin`, then `attack
   pumpkin`. Leave the room and type `stop` to end combat. `health pumpkin`
   while it lives. When it falls, a farmer may drag it out and hang a new one
   before `bury corpse` can match.
7. Priests room, Pishe's fountain: `rescue beetle` moves alignment toward good
   (`neutral`, then `barely good`, then `good` on `score`). `drown beetle` is
   the nasty path the look text names. Do not drown unless the human asks.
8. Sek accepts a hand or a heart taken from a corpse, and only with a sharp
   weapon held (`hold dagger`, then `get hand from corpse`, then `offer hand
   to sek`). Worn gloves were refused.
9. Other offerings that succeeded: `offer bucket to pishe` (fill the bucket at
   the square sandstone fountain; Pishe's own fountain refused; `offer water`
   failed), a brown linen shirt to Gapp, a fluffy pink towel to Gufnork, a
   violet cotton thread to Fish, a cardboard box to Sandelfon, a raspberry to
   Hat.
10. Name the object when two match. `tear shirt` hit the leather shirt; `tear
    black linen shirt` worked. `get picture` failed; the carried item was an
    iconograph, and `give picture to elsabeth` still worked.
11. Witch cottage: `persuade hat` before `skewer`. `get off cot` failed; walking
    `south` left the cot.
12. Append commands to the session command file as UTF-8 with no BOM.
    PowerShell `Add-Content -Encoding utf8` writes a BOM that becomes the first
    command. A pager that only matches the substring `return to continue` misses
    `press return` and a line split as `return to` then `continue`, and the next
    command is eaten. Send one blank line for `return to continue`, `press
    return`, or `h for help`.
13. Ribbon corner of the square (north of Johnny Beegud): `look ribbons`, then
    `look blue ribbon`, `look green ribbon`, `look red ribbon`, `look yellow
    ribbon`, `look magenta ribbon`, and `look cyan ribbon`. Green says
    `options colour`. Red is about changing those settings. Yellow names the
    common colours and client depths. Magenta names bold and `b_red` style
    backgrounds. Cyan says `colours list` and `term network`, `term xterm256`,
    or `term ansi` when the list looks wrong.

## Do not

- Choose a nation or enter the glowing door unless the human says to leave.
- Put passwords, account files, or character secrets in this skill.
- Stamp ready for human UAT (Bob only).
