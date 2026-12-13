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

## UNKNOWN

- Optimal primary mix per specialisation — character-specific.
- Exact parent level that unlocks each leaf — the game only said "not high enough" at melee 9, defence 9, and special 6.

## Do not

- Stamp ready for human UAT.
