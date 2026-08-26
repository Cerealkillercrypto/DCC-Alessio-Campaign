# DCC — Alessio Campaign

Nuova campagna TTRPG indipendente basata sulla filosofia architetturale del progetto fan-made
`bluebrazelton-dotcom/Dungeon-Crawler-Carl-TTRPGv2`.

> **Stato:** PRE-CAMPAIGN / SESSION ZERO

Questa repository non continua la partita di Doug/Casey del progetto sorgente. Regole e protocolli
sono stati riscritti in forma pulita per questa campagna; personaggi, inventario, thread, segreti,
piani e salvataggi partono da zero.

## Obiettivo dell'architettura

Separare ciò che **persiste** da ciò che **cambia**:

- `00_Campaign/` — regole, registri e continuità globale
- `01_Characters/` — Crawler e PNG nominati
- `02_Floors/` — pacchetti dei piani, creati prima del gioco
- `03_Sessions/` — save, handoff, recap e health check
- `04_Chaos_Engine/` — RNG esterno e validazione tabelle
- `05_Snapshots/` — copie versionate dello stato mutabile

## Flusso di un piano

1. **Build Session** — si costruisce il piano e si sigillano i segreti.
2. **Story Session** — si intrecciano thread, voci e obiettivi emotivi.
3. **Play Session** — si gioca senza inventare retroattivamente il mondo.

## Autorità meccanica

`00_Campaign/Combat_Cheat_Sheet.md` è la fonte meccanica primaria. Se un altro file la
contraddice, prevale il Cheat Sheet finché non viene formalmente aggiornato.

## Primo utilizzo

1. Aprire `00_Campaign/Session_Zero_Protocol.md`.
2. Creare il Crawler in `00_Campaign/Crawler_Dossiers.md`.
3. Eseguire una Build Session del Piano 1.
4. Popolare `02_Floors/Floor_01/floor_01_tables.json`.
5. Avviare `python 04_Chaos_Engine/validate_floor_tables.py ...`.
6. Solo dopo creare `03_Sessions/Session_001_Handoff.md` e iniziare a giocare.

## Python

Richiede solo Python 3.10+ e libreria standard.

Esempi:

```bash
python 04_Chaos_Engine/chaos_engine.py dice 1d20+3
python 04_Chaos_Engine/chaos_engine.py event 02_Floors/Floor_01/floor_01_tables.json enter_area
python 04_Chaos_Engine/chaos_engine.py loot 02_Floors/Floor_01/floor_01_tables.json
python 04_Chaos_Engine/chaos_engine.py encounter 02_Floors/Floor_01/floor_01_tables.json
python 04_Chaos_Engine/chaos_engine.py clock 02_Floors/Floor_01/floor_01_tables.json
```

## Nota

Progetto fan-made e non ufficiale. Non contiene testo dei romanzi né materiale della campagna
Doug/Casey; usa soltanto una struttura di gestione e un motore d20 ricostruiti per uso personale.
