---
name: discworld-fight-skills-advance
description: >
  Discworld MUD fighting skills: skills fighting, advance at warriors' guild,
  TM while sparring. See discworld-skills-experience for full XP economy.
  Use for DW fight advance or /discworld-fight-skills-advance.
  Does not stamp ready for human UAT.
---

# Fighting skills and advance

Companion to `discworld-skills-experience` and `discworld-mud` warrior playbook.
Surfaces: **fight, guild** (#23, #26).

**Sources (link-out):**

- [advance](https://discworld.starturtle.net/lpc/playing/documentation.c?path=%2Fhelpdir%2Fadvance)
- [taskmaster](https://discworld.starturtle.net/lpc/playing/documentation.c?path=%2Fconcepts%2Ftaskmaster)
- [Warriors' guild newbie](https://discworld.starturtle.net/lpc/playing/documentation.c?path=%2Fnewbie%2Fwarriors_guild)

## LOCKED — Inspect fighting tree

1. `skills fighting` — lists melee/ranged/points branches.
2. `skills fighting.melee.sword` (example) — drill into weapon family you carry.
3. After gear change, re-check before hard targets (`discworld-fight-consider`).

## LOCKED — Train without burning XP

- **Greg** newbie area — weapon/defence TM (`discworld-fight-newbie-greg`).
- **Taskmaster** while using the weapon type in real fights — watch `hskills`.
- Guild **teachers** in advance rooms — follow game signs; primaries depend on
  warrior **specialisation** (`discworld-mud`).

## LOCKED — Spending XP on fighting

- In guild advance room: `cost fighting` / `cost primaries` then `advance <skill>`.
- Ask human before pushing primaries past comfort budget.
- Prefer **`advance`** over **`teach`** for cost when guild allows (public player guides).

## LOCKED — Dotted skill names and money (Palace Guard lobby)

1. `advance melee` fails: "The skill melee does not exist." Use `advance fighting.melee`. `cost fighting` prints the tree and the xp pool.
2. A child skill stays locked until the parent is high enough: "You are not at a high enough level in fighting.melee to advance fighting.melee.mace yet." Same shape for `fighting.special.tactics` and `fighting.defence.parrying`.
3. No money: "Due to your lack of money, the guild cannot train you in <skill>: it would have cost you Np for a single level." `cost <skill>` shows xp and pence before you spend. Hatchett in the lobby accepted `advance` and `cost` without a separate trainer room.
4. Raising a child can also raise the parent level shown on `cost fighting`.

## LOCKED — Defence leaves and the experience stop

Hatchett at the Palace Guard entrance accepts these. They are not weapon leaves.

1. `advance fighting.defence.dodging` and `advance fighting.defence.parrying`. With defence already at 10, neither leaf asked for a higher parent. One session took dodging from 11 to 22 and parrying from 12 to 23.
2. When experience is short the game says: "Your lack of experience prevents you improving <skill>: it would have cost you N xp for a single level." `score` then prints "Your current experience is N". After that session N was 60. Blocking still wanted 237 xp, so nothing else could be bought.
3. Weapon leaves that took one level at the same desk, before the defence spend: `fighting.melee.sword`, `fighting.melee.heavy-sword`, and `fighting.melee.flail` (9 to 10, 318 xp, 3p); `fighting.melee.axe` and `fighting.melee.polearm` (9 to 10, 530 xp, 6p); `fighting.melee.dagger` (14 to 15, 686 xp, 8p). Mace had already stopped at 81 because the next level wanted 3603 xp.
4. When the operator names one weapon, stop any other `advance` loop before the next command. A later `advance fighting.melee.sword` still printed `Your lack of experience prevents you improving fighting.melee.sword: it would have cost you 2511 xp for a single level.` Sword stayed at 63. Do not record a one-session `skills` table as a playbook.

## UNKNOWN

- Optimal primary mix per specialisation — character-specific.
- Exact parent level that unlocks each leaf — the game only said "not high enough" at melee 9, defence 9, and special 6.

## Do not

- Stamp ready for human UAT.
