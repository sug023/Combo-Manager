# MK Combo Book

A terminal-based combo reference tool for Mortal Kombat. Browse combos by game, character, and category — with real-time button translation for any controller layout.

---

## Requirements

- Python 3.10+
- [colorama](https://pypi.org/project/colorama/)

```
pip install colorama
```

---

## Setup

Place both files in the same folder:

```
mk1_kombos/
├── main.py
└── combos.json
```

Run:

```
python main.py
```

---

## Navigation

The menu has four levels: **Game → Character → Category → Combos**.

| Key | Action |
|-----|--------|
| `0`–`9` | Select the numbered option |
| `B` | Go back one level |
| `M` | Jump back to game select |
| `C` | Change controller layout |
| `L` | Open notation legend |
| `Q` | Quit |

Layout can be changed from **any screen** at any time.

---

## Controller Layouts

Combos are stored in the universal MK numeric standard and translated on the fly.

| # | Button | Numeric | PlayStation | Xbox / PC |
|---|--------|---------|-------------|-----------|
| 1 | Front Punch | `1` | `□` | `X` |
| 2 | Back Punch  | `2` | `△` | `Y` |
| 3 | Front Kick  | `3` | `✕` | `A` |
| 4 | Back Kick   | `4` | `○` | `B` |

Default is **Numeric** — the same notation used in tier lists and combo guides.

---

## Notation Legend

| Symbol | Meaning |
|--------|---------|
| `~` | Cancel / link into next attack |
| `DF` | ↓→ down-forward diagonal |
| `DB` | ↓← down-back diagonal |
| `BF` | ←→ back-to-forward motion |
| `DU` | ↓↑ down-up / uppercut motion |
| `J` | Jump |
| `DASH` | Quick dash forward |
| `EX` | Enhanced move (costs one meter bar) |
| `FB` | Fatal Blow — usable at low health |
| `AIR` | Perform while airborne |
| `BK` | Block button |
| `UP+K` | Up + kick |
| `F+K` | Forward + kick |

---

## combos.json Structure

```json
{
  "games": {
    "Mortal Kombat 1": {
      "characters": {
        "character_name": {
          "combo_categories": {
            "bnbs": {
              "combos": [
                "→23, 4 ~ DF + 3, J 233 ~ DB + 4"
              ]
            }
          }
        }
      }
    }
  }
}
```

### Supported categories

Any category name works. Common ones:

`starters` · `bnbs` · `loops` · `mixups` · `setups` · `corner` · `kameo_routes` · `air_confirms` · `fatal_blow`

### Adding a character

Add a new key under `characters` in the relevant game. Combos must be written in the **numeric standard** (1 2 3 4) — the tool handles translation.

### Adding a game

Add a new key under `games` at the top level. Multiple games are fully supported.

---
# Credits
The combos already in the JSON file were taken from https://www.youtube.com/watch?v=Xw_VdAhfn1M