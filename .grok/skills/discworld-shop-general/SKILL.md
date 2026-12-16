---
name: discworld-shop-general
description: >
  Discworld MUD general stores and grocers: food, containers, sobriety.
  Use when the user says DW general store, buy food AM, Grog's Groceries, or
  /discworld-shop-general.
  Does not stamp ready for human UAT.
---

# General shops

Companion to `mud-skill` and `discworld-money-currency`.
Surfaces: **shop, location** (#23, #26 FIX).

**Sources (link-out):**

- [Grog's Groceries (Kefka DB)](https://dw.daftjunk.com/items/index.php?item=162&shop=21)
- [Fresh Fruit on Baker (Kefka DB)](https://dw.daftjunk.com/items/index.php?item=162&shop=21)
- [Corn on the cob — purchase locations](https://dw.daftjunk.com/items/index.php?item=158)
- [Goth mudder AM shop A–Z](http://gothmudders.com/maps/atoz.htm)
- [Making money — general stores](https://dwwiki.mooo.com/wiki/Making_money)

## LOCKED — Named shops (Ankh-Morpork)

| Shop (public name) | Location (public text) | Notes |
|--------------------|------------------------|--------|
| **Grog's Groceries** | **Middle of Fast Lane**, Ankh-Morpork | Groceries: corn, carrots, apples, cabbage, potatoes, cheese, buns, ham (Kefka shop 21 / item location text) |
| **Fresh Fruit on Baker** | **Baker Street**, near God Street intersection | Fruit and veg price list on Kefka (carrots, melons, etc.) |
| **Holbrook's General Shop** | Grid **A7** on public AM map index | Listed under General Shops (atoz.htm) |
| **Elm Street General Shop** | Grid **B6** (atoz.htm) | General store class — verify stock in room |

## LOCKED — Workflow

1. Pay in **AM dollars** (or local currency) shown on price tags.
2. Food/drink affects **sobriety** — relevant before Greg training (`discworld-fight-newbie-greg`).
3. `buy` only what human approves; keep travel rations before carriages (`discworld-travel-transport`).
4. General stores buy loot for less than fences — `discworld-shop-pawn-trade` / Making money wiki.

## LOCKED — Filigree Street general shop (seen)

1. Thee Filigree Street General Shoppe is south of the Filigree room with four exits (west, east, north, south), the one with dogs and gnolls. One exit: north.
2. `sell <item>` refuses what you are holding or wearing ("You decide not to sell the dagger, because you are wearing or holding it") and then says you have nothing to sell, even when a spare is in the bag. `unwield dagger` failed ("Try something else"). `unhold dagger` put it down. A second `sell dagger` sold the spare. `hold dagger` took the one that was left.
3. `value all` in the shop lists what it will pay. A burnt torch, writing paper, the Palace Guard voucher, the cap, and the sash were not worth enough. `sell writing paper` still answered about the voucher. `remove gloves` then `sell gloves` sold the gloves.
4. Do not sell the held weapon you mean to train (mace for Palace Guard `fighting.melee.mace`). Do not sell the worn leather shirt. `sell shirt` prefers a carried mail shirt, then refuses the worn leather shirt with "You decide not to sell the leather shirt, because you are wearing or holding it."
5. `sell` does not see items inside the satchel ("Cannot find ... in your inventory"). `get <item> from satchel`, then `sell <item>`. If the shop refuses, `put <item> in satchel`.
6. A medium satchel pocket refuses a heavy piece ("too heavy to put in a pocket"). Light clothes (apron, shorts, gloves, some shoes) fit. Carrying too many loose items fumbles one ("Whoops! You tried to carry too many things and fumbled ..."). Pack or sell before the next `get`.
7. A full shop says "Sorry, the shop is full up and isn't buying items!" A worthless piece says "not worth enough to accept."
8. Krazzander's Magic Tricks is the south door of the Filigree room with the odd-looking shop (west of the four-exit shop room, toward the Drum). `sell` there prints `What?`. The small north door of the four-exit room (cured head of Queen Shelox) was not entered.
9. `list` at Thee Filigree Street General Shoppe includes a lightable torch. `buy torch` bought one for 12p. A burnt torch already in the satchel does not light. Take the new one with `get lightable torch from satchel`.
10. Light only when the room says it is dark (`Something.  It's dark here, isn't it?`): `hold torch` then `light torch`. A street lamp or a fully described indoor room is already lit. `unhold torch` there prints `You extinguish the lightable torch.` and `You put down a lightable torch.` The torch is then in inventory, not on the floor: `get torch` says `Cannot find "torch", no match.` `put torch in satchel` stows it. Do not leave it lit in a lit room.
11. The selling shop is the south door of the four-exit Filigree room whose prose mentions both the cured head of Queen Shelox (north) and the Mended Drum to the west. That mention is not the pub. `look in backpack`, then `get <full name> from backpack`, then `sell <full name>`. A refusal (`not worth enough`, `no value`, shop full) goes back with `put <item> in backpack`. Keep Creator Collector Cards, receipt slips, and the tea bottle. `inv backpack` is not a command (`See "syntax inv"`).
12. A room with `one obvious exit` is inside a shop or tent. A parser that only matches `obvious exits` will not see it. Leave by that single exit at once (leatherworking tent on the Plaza of Broken Moons; All Jolson's restaurant east of Turnwise Broadway).

## UNKNOWN

- Live stock counts — room text only.
- Other cities' general stores — use Kefka city filter; not tabulated here.

## Do not

- Invent shop ENAMEs off-map.
- Stamp ready for human UAT.
