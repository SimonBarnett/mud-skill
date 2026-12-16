---
name: discworld-guild-warrior
description: >
  Discworld MUD Warriors' guild playbook leaflet.
  Does not stamp ready for human UAT.
---

# Warriors'

Companion to `mud-skill` and `discworld-mud`. Surfaces: **guild, fight, lore** (#23, #26 FIX).
No invented host, port, or credentials.

**Sources (link-out):**

- https://discworld.starturtle.net/lpc/playing/documentation.c?path=%2Fnewbie%2Fwarriors_guild
- https://discworld.starturtle.net/
- https://dwwiki.mooo.com/wiki/Guilds

## LOCKED

1. LOCKED — Read in-game `/doc/newbie/warriors_guild` and guild help before join (starturtle URL above).
2. LOCKED — Human confirms guild join — resign is painful; load `discworld-mud` class table.
3. LOCKED — Train via `advance` in guild advance rooms and TM (`discworld-skills-experience`); ask before big XP spends.
4. LOCKED — Combat and theft default human-in-the-loop (`mud-skill` combat gate).
5. LOCKED — Specialisation chosen at join — read `warrior_specialisations` doc.
6. LOCKED — Greg newbie combat (`discworld-fight-newbie-greg`); primaries follow spec.
7. LOCKED — Full numbered playbook in `discworld-mud` warrior section.

## LOCKED — Palace Guard lobby (seen leaving Pumpkin Town)

1. Travel door `choose morpork ankh-morpork` then `enter door` lands in the Mended Drum. One way. Do not start a fight in the Drum.
2. East along Filigree Street. At the corner whose only exits are northeast and west, go northeast. South from that corner fails. Do not go south into the Assassins' Guild shadow (exits southwest, east, and south).
3. East onto Peasant Parade (palace front). Then south and southeast along the palace wall, past the post office, to the corner with exits northwest and east (fat troll child). East until the exits are northeast and west. Northeast, northwest to the palace gate, southwest into the headquarters.
4. Robert Hatchett stands on the desk. `join` then `yes` once. One guild and one specialisation. Palace Guard is the Ankh-Morpork warriors spec. The open Palace Guard Guide says avoid the Shades east of Cockbill Street.
5. Guide page 4: `open guide to page 4` then `read guide`. `read 4 in guide` fails ("page is too big"). Page 4 lists the leaf skills (mace, sword, parrying, tactics, and the rest).
6. Robert Hatchett advances skills. He does not teach commands. `say teach me please` at the desk gets `You need to see your trainer`. `advance commands` and `advance other.commands` do not exist. `commands` listed only `newbie` and `rearrange`.
7. Sergeant Bacchus stands in the Palace Guard training room. From the lobby, southwest opens the double doors into a dark courtyard (light a torch; `discworld-shop-general`). Northwest from that courtyard opens the training room (exits northwest and southeast). The northwest hall from the lobby is the message room, not the trainer. The training room is lit; unhold the torch there.
8. In the training room, `say teach me please`. If he says you are not ready for any new commands, stop. `learn feint from bacchus` then says the skill is invalid or he is not teaching it. Public command table (not a substitute for his offer): feint needs `fighting.special` 10, guard needs blocking 10, bash and the other weapon strikes need `fighting.special.weapon` 15. Seen while he refused: special 7, blocking 8, weapon 7.

## UNKNOWN

- Optimal weapon pair per spec — character build.
- Citizenship versus Morpork nationality. The guide says leaders must be citizens. `choose` set nationality only.

## Do not

- Invent room ENAMEs or login details.
- Stamp ready for human UAT (Bob only).
