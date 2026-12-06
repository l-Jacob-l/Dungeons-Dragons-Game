# Dungeons & Dragons Text Adventure

A turn-based fantasy adventure that runs in the terminal, written in Python. You play a traveler on the way to the castle of riches. You fight a goblin and then a dragon, using 20-sided dice rolls to decide every move.

**Written:** 2024–2025 (uploaded to GitHub later; see the commit history for the upload date)

## What it does
- **Dice combat:** each turn you pick Attack, Befriend, Heal, or Inventory, and a d20 roll decides how it goes. That can be anything from hitting yourself on a 1 to wiping out the enemy on a 20. Enemies roll back, and the dragon always rolls 10–20.
- **Loot drops:** beating an enemy rolls for a drop: common (40%), uncommon (19%), or legendary (6%). The goblin and the dragon each have their own drop table.
- **Inventory:** items you pick up or buy go into a numbered inventory.
- **Gold and a shop:** you collect gold after fights. A shopkeeper at the end sells swords, maces, heal potions, and strength potions.
- **Optional delays:** turn pauses on or off to change how fast the text appears.

## Concepts used
Functions, global state, dictionaries for HP tracking, lists, `while` game loops, random numbers, nested conditionals, and an `Enum` module (`constants.py`) for item names.

## Running it
Requires Python 3.

```
python main.py
```
