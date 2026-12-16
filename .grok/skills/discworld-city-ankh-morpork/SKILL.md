---
name: discworld-city-ankh-morpork
description: >
  Discworld MUD city guide for Ankh-Morpork: locations, shops, guilds, lore.
  Use when the user says AM, Ankh-Morpork, city guide, or /discworld-city-ankh-morpork.
  Does not stamp ready for human UAT.
---

# Ankh-Morpork (city guide)

Companion to `mud-skill` and `discworld-mud`. Surfaces: **city, location, shop, guild, lore** (#23, #26).

**Sources (link-out):** [Discworld MUD wiki](https://discworld.starturtle.net/),
[discworldmud.org](https://www.discworldmud.org/),
[Travel / carriages](https://dwwiki.mooo.com/wiki/Travel)

## LOCKED — First visit

1. Load **`discworld-ankh-survival`** for minutes 0–10 (lit streets, thieves, recruiter).
2. Morporkian nationality often starts AM-facing — carry **AM dollars**
   (`discworld-money-currency`).
3. Major **guild quarter** landmarks — `discworld-location-am-guild-quarter`;
   warriors/thieves/assassins/wizards cluster in AM canon.

## LOCKED — Commerce streets (public shop DBs)

Weapon and armour examples (verify in game):

- **Tenth Egg Street** (west) — armoury + upstairs weapon emporium
  (`discworld-shop-weapons`).
- **Treacle Street** — Kernab's weaponry (`discworld-shop-weapons`).
- **Elm Street** (west of The Pitts) — Elm Street Forge weapons + armour
  (`discworld-shop-armour`).

Use Kefka DB or wiki for fuller lists — do not treat as exhaustive LOCKED map.

## LOCKED — Travel hubs

- **Five city carriage routes** plus stops linking to intercontinental lines (wiki).
- **Docks** — `discworld-location-am-docks` (sea routes; human OK).
- **Sewers** — high risk; not for newbies (`discworld-location-am-sewers`).

## LOCKED — Law and danger

- Watch, guild legal theft (Thieves' Guild), and illegal acts risk fines/jail —
  heed game messages (`discworld-lore-guild-politics`).

## LOCKED — Two local quests that paid experience

Move only on a direction in the `obvious exits` line. A compass word that appears only in the room prose is not an exit. A bad move prints `What?`, `That doesn't work.`, or `Try something else.`

1. Errand Runner (level 3, 75000 xp and 25 Ankh-Morpork dollars). Post Office on Widdershins Broadway, sorting room through the pine door. `say details`, `say yes`, `say easy`. Do not say `hard` (that parcel leaves the city). `deliver parcel` can redirect. One chain ended at Gimlet's Hole Food Delicatessen: Cable Street near Treacle Mine Road, door south off the street. Success text includes "You have completed the quest Errand Runner".
2. Sentimentalist (level 1, 15000 xp, grants emote). The palace entrance is the west exit on Turnwise Broadway where the road curves, west of the Maul junction. Follow the bureaucracy corridor west. The fluffy door at the far west end is not the teacher. One room east of that end, the colourful pine door north is Roger's office. `lsay merus in pectum et in aquama`, wait until he asks for a bing, then `bing excitedly roger`.

`quests list uncompleted ankh-morpork` on this client still printed the full uncompleted list. Do not treat that print as an area filter.

## LOCKED — Street loops that are not a route

1. Do not reverse the last step, and do not send `look` between moves. The move text is the room. A prefer-list that tries east before continuing west walks back and forth between the Ankh ferry and the first room of Washer Way.
2. Hubwards Gate: east is the cabbage fields (`journey east`). Do not take it. Northwest returns into the city. A city guard and a street urchin standing together are a group.
3. The palace gate room lists only southeast and southwest. Southwest opens Palace Guard HQ (Robert Hatchett). "Patrician's Palace" in a distance sentence is not that room. From the Widdershins Broadway shed corner, Upper Broadway is northeast. Southeast is Geremiah Codger's shed (one exit back). Do not stay there.
4. South from the Endless Street / Vagabond Street junction runs to Hubwards Gate. It is not the way to Filigree Street.

## UNKNOWN

- Live quest NPC rooms and festival closures — session-specific.
- Quiet Leader was not finished. The rear of the Ankh-Morpork Opera House was visited: northeastern Pseudopolis Yard, stage door to the south, exits north, east, west and southeast. Standing there without the mime did not print a completion line. Do not lock the quest as done until that line appears.
- Isle of Gods from the Cheapside / Filigree junction: north to the end of Cheapside, north onto Rime Street, north across Contract Bridge, then Brewer Street toward Lower Broadway (northeast or north only when that word is a listed exit). North from the upper end of Lower Broadway enters Pseudopolis Yard. The Opera House stands in the centre. West off the Short Street / Attic Bee junction is the Shades. Do not take it.

## Do not

- Invent host/login or room ENAMEs.
- Stamp ready for human UAT.
