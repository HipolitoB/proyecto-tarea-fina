# proyecto-tarea-fina

## About

**Proyecto Tarea Fina** is a structured, rights-respecting archive and direct-link index for **Patricio Rey y sus Redonditos de Ricota** custom songs across multiple rhythm games.

> [!IMPORTANT]
> **No Copyrighted Files Hosted:** This repository does **not** store copyrighted audio, stems, or compiled chart binaries. Every entry provides **direct external links** to community platforms (such as [RhythmVerse](https://rhythmverse.co/), CCDG, Enchor/Chorus, and Reddit) while preserving full credit to the original composers/authors and community charters.

## Target Rhythm Games & Formats

| Game / Engine | Abbreviation | Notes |
| --- | --- | --- |
| **Guitar Hero: Warriors of Rock** | `GH:WoR` | Console / RPCS3 custom packages |
| **Rock Band 3** | `RB3` | `.con` / Xbox 360 / RPCS3 customs |
| **Guitar Hero World Tour: Definitive Edition** | `GHWTDE` | PC Definitive Edition song mods |
| **Clone Hero / YARG** | `CH / YARG` | `.chart` / `.mid` + `.ini` packages |

## Repository Structure

```text
proyecto-tarea-fina/
├── catalog/
│   └── index.json          # Machine-readable catalog of indexed songs & redirect checks
├── scripts/
│   └── verify_links.py     # Offline/online link & Markdown structure validator
├── songs/
│   ├── README.md           # Entry template & attribution rules
│   └── <Artist> - <Song>.md
├── tests/
│   └── test_verify_links.py
└── .github/workflows/ci.yml
```

## How to Use

### Validate Song Entries

```bash
# Structural check (offline)
python scripts/verify_links.py

# Live HTTP redirect check against external URLs
python scripts/verify_links.py --check-live
```

### Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

## Attribution & Rights

All musical compositions and recordings belong to **Patricio Rey y sus Redonditos de Ricota** and their respective rights holders. Chart authoring credits belong to each community charter listed in the individual song files and on the target hosting platform (e.g., RhythmVerse).
